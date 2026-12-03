# Past papers (stage 13)

One file per Paper I: `<SUBJECT>/<YEAR>-<MEDIUM>-paper1.json` (for example `SCI/2022-en-paper1.json`).
The format and the commands are documented at the top of `services/content/content_service/past_papers.py`.

Rules:
- Type the 40 questions exactly as published, in official order (`...PP2022.EN.Q01` to `Q40`), and check
  every answer against the official answer key.
- Map each question to a chapter (`chapter_id`); a second person checks the mapping and their name goes in
  `reviewed_by`.
- Never edit a past-paper question afterwards (fix a typing mistake only to match the official paper).
- Paper II and the marking scheme are uploaded as PDFs with `python -m content_service.past_papers upload-pdf`.
- Attribution: Department of Examinations, Sri Lanka.
