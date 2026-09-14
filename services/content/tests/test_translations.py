"""Stage 17: translation validation, the workbook round trip, and Sinhala/Tamil PDFs."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

import pymupdf
import uharfbuzz as hb

from content_service.papers.generate import generate
from content_service.papers.scripts import FONT_DIR, wrap_scripts
from content_service.supabase_client import SupabaseClient
from content_service.translations import (
    TranslationFile,
    export_workbook,
    import_workbook,
    script_share,
    validate_translation,
)
from tests.conftest import make_chapter, write_tree
from tests.fake_db import FakeDB

CH = "SL_OL.SCI.G10.C09"
SI = "ප්‍රභාසංශ්ලේෂණය සඳහා අවශ්‍ය වන්නේ කුමක්ද?"
TA = "ஒளிச்சேர்க்கைக்கு என்ன தேவை?"


def english() -> dict:
    return make_chapter(chapter_id=CH, with_image=False)


def tr(questions: dict, medium: str = "si") -> TranslationFile:
    return TranslationFile.model_validate({"chapter_id": CH, "medium": medium, "reviewed_by": "A. Teacher",
                                          "reviewed_on": "2026-11-28", "questions": questions})


def test_script_check():
    assert script_share(SI, "si") > 0.9
    assert script_share("What does a plant need?", "si") == 0
    assert script_share("H2O", "si") is None            # too few letters to judge
    assert script_share(TA, "ta") > 0.9


def test_validator_rejects_option_count_and_latin_text():
    good = tr({f"{CH}.Q001": {"stem": SI, "options": ["අ", "ආ", "ඇ", "ඈ"]}})
    assert validate_translation(good, english()) == []
    bad = tr({f"{CH}.Q001": {"stem": SI, "options": ["අ", "ආ", "ඇ"]},
              f"{CH}.Q002": {"stem": "This is still English text", "options": ["a", "b", "c", "d"]}})
    errors = validate_translation(bad, english())
    assert any("3 options, English has 4" in e for e in errors)
    assert any("Q002 stem: not Sinhala script" in e for e in errors)
    wrong_column = tr({f"{CH}.Q001": {"stem": TA, "options": ["அ", "ஆ", "இ", "ஈ"]}})
    assert any("not Sinhala script" in e for e in validate_translation(wrong_column, english()))


def test_workbook_round_trip(tmp_path: Path):
    from openpyxl import load_workbook

    write_tree(tmp_path, [english()])
    book = tmp_path / "ch09.xlsx"
    export_workbook(tmp_path, CH, book)
    wb = load_workbook(book)
    ws = wb["questions"]
    head = [c.value for c in ws[1]]
    ws.cell(row=2, column=head.index("si_stem") + 1, value=SI)
    ws.cell(row=2, column=head.index("si_options") + 1, value="අ | ආ | ඇ | ඈ")
    ws.cell(row=3, column=head.index("ta_stem") + 1, value=TA)
    ws.cell(row=3, column=head.index("ta_options") + 1, value="அ | ஆ | இ | ஈ")
    wb.save(book)
    written, errors = import_workbook(tmp_path, book, "A. Teacher", dt.date(2026, 11, 28))
    assert errors == [] and {p.name for p in written} == {"ch09.si.json", "ch09.ta.json"}
    si = json.loads((tmp_path / "SL_OL/SCI/G10/ch09.si.json").read_text(encoding="utf-8"))
    assert si["questions"][f"{CH}.Q001"]["options"] == ["අ", "ආ", "ඇ", "ඈ"] and si["reviewed_by"] == "A. Teacher"


def test_wrong_column_in_the_workbook_is_caught(tmp_path: Path):
    from openpyxl import load_workbook

    write_tree(tmp_path, [english()])
    book = tmp_path / "ch09.xlsx"
    export_workbook(tmp_path, CH, book)
    wb = load_workbook(book)
    ws = wb["questions"]
    head = [c.value for c in ws[1]]
    ws.cell(row=2, column=head.index("si_stem") + 1, value=TA)            # Tamil typed in the Sinhala column
    ws.cell(row=2, column=head.index("si_options") + 1, value="1 | 2 | 3 | 4")
    wb.save(book)
    written, errors = import_workbook(tmp_path, book, "A. Teacher", dt.date(2026, 11, 28))
    assert written == [] and any("not Sinhala script" in e for e in errors)


def test_sinhala_questions_pdf_renders_every_stem_without_missing_glyphs():
    db = FakeDB()
    db.load_chapter_file("SL_OL/SCI/G10/ch09.json")
    stems = {}
    for i, q in enumerate(x for x in db.questions if x["kind"] == "mcq"):
        if i < 10:
            stems[q["id"]] = f"{SI} ({i + 1})"
            q["texts"].append({"medium": "si", "stem": stems[q["id"]], "options": ["අ", "ආ", "ඇ", "ඈ"], "explanation": None})
    with SupabaseClient("http://s.test", "k", transport=db.transport()) as client:
        [res] = generate(client, "SL_OL.SCI.G10.C09", ("questions",), medium="si")
    assert res.status == "uploaded" and res.storage_path.endswith("questions-si-v" + res.storage_path.split("-v")[-1])
    with pymupdf.open(stream=db.objects[("papers", res.storage_path)], filetype="pdf") as doc:
        text = "".join(p.get_text() for p in doc)
        fonts = {f[3] for p in doc for f in p.get_fonts()}
    assert sum(0x0D80 <= ord(c) <= 0x0DFF for c in text) > 100        # Sinhala text is in the PDF
    assert any("NotoSansSinhala" in f for f in fonts)                   # with the embedded Sinhala font
    # font analysis: shaping every stem with that font uses no .notdef (glyph 0)
    font = hb.Font(hb.Face(hb.Blob((FONT_DIR / "NotoSansSinhala-Regular.ttf").read_bytes())))
    for stem in stems.values():
        buf = hb.Buffer()
        buf.add_str(stem.split(" (")[0])
        buf.guess_segment_properties()
        hb.shape(font, buf, {})
        assert all(g.codepoint != 0 for g in buf.glyph_infos), stem


def test_wrap_scripts_only_wraps_sinhala_and_tamil_runs():
    assert wrap_scripts("H<sub>2</sub>O ජලය") == 'H<sub>2</sub>O <font name="NotoSinhala">ජලය</font>'
    assert wrap_scripts(f"1. {TA}") == f'1. <font name="NotoTamil">{TA[:-1]}</font>?'      # ? stays in the Latin font
