"""Stage 9 acceptance tests: generation from database content, idempotence, watermarking, access."""

from __future__ import annotations

import json
import re
import time
import uuid
from datetime import UTC, datetime, timedelta

import jwt
import pymupdf
import pytest
from cryptography.hazmat.primitives.asymmetric import ec
from fastapi.testclient import TestClient

from content_service.auth import TokenVerifier
from content_service.main import create_app
from content_service.papers.generate import generate
from content_service.papers.watermark import stamp
from content_service.supabase_client import SupabaseClient
from content_service.textbook import parse_map, split
from tests.fake_db import REPO, FakeDB

C09 = "SL_OL.SCI.G10.C09"
ISSUER = "http://localhost:54321/auth/v1"
STUDENT, TEACHER = str(uuid.uuid4()), str(uuid.uuid4())
KEY = ec.generate_private_key(ec.SECP256R1())


class FakeJWKS:
    """Stands in for the project's JWKS endpoint: one ES256 key with kid 'test'."""

    class _Key:
        key = KEY.public_key()

    def get_signing_key_from_jwt(self, token: str):
        if jwt.get_unverified_header(token).get("kid") != "test":
            raise jwt.PyJWKClientError("unknown kid")
        return self._Key()


def token(sub: str, minutes: int = 30, key=KEY, kid: str = "test") -> str:
    now = datetime.now(UTC)
    claims = {"sub": sub, "aud": "authenticated", "role": "authenticated", "iss": ISSUER,
              "iat": now, "exp": now + timedelta(minutes=minutes)}
    return jwt.encode(claims, key, algorithm="ES256", headers={"kid": kid})


def text_of(pdf: bytes) -> list[str]:
    with pymupdf.open(stream=pdf, filetype="pdf") as doc:
        return [page.get_text().replace(" ", " ") for page in doc]


def squash(s: str) -> str:
    """Compare text ignoring layout: no markup braces, no whitespace."""
    s = re.sub(r"[_^]\{([^}]*)\}", r"\1", s)
    return re.sub(r"\s+", "", s)


@pytest.fixture(scope="module")
def db() -> FakeDB:
    fake = FakeDB()
    fake.load_chapter_file("SL_OL/SCI/G10/ch09.json")
    fake.add_user(STUDENT, "TEST1")
    fake.add_user(TEACHER, "TEACH", role="teacher")
    with SupabaseClient("http://supabase.test", "service-key", transport=fake.transport()) as client:
        fake.first_run = generate(client, C09)
        fake.second_run = generate(client, C09)
    return fake


def paper(db: FakeDB, kind: str) -> dict:
    return next(p for p in db.papers if p["kind"] == kind and p["chapter_id"] == C09)


@pytest.fixture
def api(db: FakeDB):
    app = create_app(lambda s: SupabaseClient(s.supabase_url, s.supabase_service_role_key, transport=db.transport()),
                     lambda s: TokenVerifier(s.supabase_url, jwks_client=FakeJWKS()))
    with TestClient(app) as c:
        yield c


# ---- generation ------------------------------------------------------------------------------
def test_questions_pdf_has_every_mcq_stem_in_order_and_no_answers(db: FakeDB):
    pdf = db.objects[("papers", paper(db, "questions")["storage_path"])]
    text = squash("".join(text_of(pdf)))
    data = json.loads((REPO / "content/SL_OL/SCI/G10/ch09.json").read_text(encoding="utf-8"))
    stems = [q["stem"] for q in data["chapter"]["questions"] if q["kind"] == "mcq"]
    assert len(stems) >= 100
    at = 0
    for i, stem in enumerate(stems, 1):
        found = text.find(squash(stem), at)
        assert found >= 0, f"MCQ {i} missing or out of order: {stem[:60]}"
        at = found + 1
    assert "ANSWERKEY" not in text
    explanations = [k["explanation"] for k in data["answer_keys"].values() if k.get("explanation")]
    assert not [e for e in explanations if len(e) > 25 and squash(e) in text]


def test_answers_pdf_is_separate_and_has_the_key(db: FakeDB):
    text = "".join(text_of(db.objects[("papers", paper(db, "answers")["storage_path"])]))
    assert "ANSWER KEY" in text and "Section A" in text


def test_fonts_are_embedded(db: FakeDB):
    for p in db.papers:
        with pymupdf.open(stream=db.objects[("papers", p["storage_path"])], filetype="pdf") as doc:
            for page in doc:
                for xref, ext, _type, name, *_ in page.get_fonts():
                    assert ext != "n/a", f"{p['kind']}: font {name} (xref {xref}) is not embedded"


def test_generation_twice_uploads_once(db: FakeDB):
    uploaded = [r for r in db.first_run if r.status == "uploaded"]
    assert {r.kind for r in uploaded} == {"questions", "answers", "notes", "activities"}
    assert all(r.status in ("skipped", "empty") for r in db.second_run)
    assert sum(1 for b, _ in db.uploads if b == "papers") == len(uploaded)
    for r in uploaded:
        assert re.fullmatch(rf"{re.escape(C09)}/{r.kind}-en-v[0-9a-f]{{8}}\.pdf", r.storage_path)


# ---- watermark -------------------------------------------------------------------------------
def test_download_by_TEST1_is_watermarked_on_every_page(api, db: FakeDB):
    r = api.get(f"/papers/{paper(db, 'questions')['id']}/download", headers={"Authorization": f"Bearer {token(STUDENT)}"})
    assert r.status_code == 200 and r.headers["content-type"] == "application/pdf"
    assert r.headers["content-disposition"] == f'attachment; filename="{C09}-questions-en.pdf"'
    pages = text_of(r.content)
    assert len(pages) > 1 and all("TEST1" in p and "Downloaded by TEST1 on" in p for p in pages)


def test_watermark_adds_under_400_ms_for_10_pages(db: FakeDB):
    src = db.objects[("papers", paper(db, "questions")["storage_path"])]
    with pymupdf.open(stream=src, filetype="pdf") as doc, pymupdf.open() as ten:
        while ten.page_count < 10:
            ten.insert_pdf(doc, to_page=min(doc.page_count, 10 - ten.page_count) - 1)
        ten_pages = ten.tobytes()
    stamp(ten_pages, "WARMUP")
    start = time.perf_counter()
    stamp(ten_pages, "TEST1")
    assert (time.perf_counter() - start) * 1000 < 400


# ---- access rules ----------------------------------------------------------------------------
def test_answers_need_20_answered_questions(api, db: FakeDB):
    url = f"/papers/{paper(db, 'answers')['id']}/download"
    auth = {"Authorization": f"Bearer {token(STUDENT)}"}
    db.answered[(STUDENT, C09)] = 5
    r = api.get(url, headers=auth)
    assert r.status_code == 403 and r.json()["detail"] == "answers_locked"
    db.answered[(STUDENT, C09)] = 20
    assert api.get(url, headers=auth).status_code == 200


def test_teachers_get_answers_and_the_class_set(api, db: FakeDB):
    auth = {"Authorization": f"Bearer {token(TEACHER)}"}
    assert api.get(f"/papers/{paper(db, 'answers')['id']}/download", headers=auth).status_code == 200
    r = api.get(f"/chapters/{C09}/class-set", headers=auth)
    assert r.status_code == 200
    text = "".join(text_of(r.content))
    assert "SECTION A" in text and "ANSWER KEY" in text and "TEACH" in text
    student = api.get(f"/chapters/{C09}/class-set", headers={"Authorization": f"Bearer {token(STUDENT)}"})
    assert student.status_code == 403


def test_unpublished_chapter_is_not_found(api, db: FakeDB):
    db.chapters[C09]["published"] = False
    try:
        r = api.get(f"/papers/{paper(db, 'questions')['id']}/download", headers={"Authorization": f"Bearer {token(STUDENT)}"})
        assert r.status_code == 404
    finally:
        db.chapters[C09]["published"] = True


@pytest.mark.parametrize("bad", [
    pytest.param(lambda: token(STUDENT, minutes=-5), id="expired"),
    pytest.param(lambda: token(STUDENT)[:-4] + ("AAAA" if not token(STUDENT).endswith("AAAA") else "BBBB"), id="tampered-signature"),
    pytest.param(lambda: token(STUDENT, key=ec.generate_private_key(ec.SECP256R1())), id="wrong-key"),
    pytest.param(lambda: jwt.encode({"sub": STUDENT, "aud": "authenticated", "role": "authenticated",
                                     "exp": datetime.now(UTC) + timedelta(minutes=5)}, "x" * 32, algorithm="HS256"),
                 id="hs256-without-secret"),
    pytest.param(lambda: "not-a-jwt", id="garbage"),
])
def test_bad_tokens_get_401(api, db: FakeDB, bad):
    r = api.get(f"/papers/{paper(db, 'questions')['id']}/download", headers={"Authorization": f"Bearer {bad()}"})
    assert r.status_code == 401


def test_missing_token_gets_401(api, db: FakeDB):
    assert api.get(f"/papers/{paper(db, 'questions')['id']}/download").status_code == 401


def test_tampered_claims_get_401(api, db: FakeDB):
    head, _payload, sig = token(STUDENT).split(".")
    forged = jwt.utils.base64url_encode(json.dumps({"sub": TEACHER, "aud": "authenticated", "role": "authenticated",
                                                    "exp": 4102444800}).encode()).decode()
    r = api.get(f"/papers/{paper(db, 'answers')['id']}/download", headers={"Authorization": f"Bearer {head}.{forged}.{sig}"})
    assert r.status_code == 401


# ---- textbook splitting ----------------------------------------------------------------------
def test_textbook_split_by_chapter_map():
    with pymupdf.open() as book:
        for i in range(1, 13):
            book.new_page().insert_text((72, 72), f"Book page {i}")
        pdf = book.tobytes()
    ranges = parse_map({"SL_OL.SCI.G10.C01": [1, 4], "SL_OL.SCI.G10.C02": [5, 12]}, 12)
    parts = split(pdf, ranges)
    assert [len(text_of(parts[c])) for c in ranges] == [4, 8]
    assert "Book page 5" in text_of(parts["SL_OL.SCI.G10.C02"])[0]
    with pytest.raises(ValueError, match="outside"):
        parse_map({"SL_OL.SCI.G10.C01": [10, 14]}, 12)
    with pytest.raises(ValueError, match="not a chapter id"):
        parse_map({"chapter one": [1, 2]}, 12)


def test_class_set_has_a_copy_per_member_and_the_class_code_on_every_page(api, db: FakeDB):
    class_id = str(uuid.uuid4())
    db.classes[class_id] = {"teacher": TEACHER, "code": "ABC234", "members": 3}
    q_pages = len(text_of(db.objects[("papers", paper(db, "questions")["storage_path"])]))
    a_pages = len(text_of(db.objects[("papers", paper(db, "answers")["storage_path"])]))
    r = api.get(f"/chapters/{C09}/class-set?class_id={class_id}", headers={"Authorization": f"Bearer {token(TEACHER)}"})
    assert r.status_code == 200
    pages = text_of(r.content)
    assert len(pages) == 3 * q_pages + a_pages
    assert all("ABC234" in p and "Class set ABC234 on" in p for p in pages)
    assert r.headers["content-disposition"] == f'attachment; filename="{C09}-class-set-ABC234.pdf"'
    other = str(uuid.uuid4())
    db.classes[other] = {"teacher": str(uuid.uuid4()), "code": "ZZZ999", "members": 5}
    assert api.get(f"/chapters/{C09}/class-set?class_id={other}", headers={"Authorization": f"Bearer {token(TEACHER)}"}).status_code == 403
