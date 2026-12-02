# Pearson Edexcel A-level Geography (9GE0) revision site

Built the same way as the other Stanley Studying Section sites: everything in `site/` is generated — never edit it by hand.

## Rebuild

```
python tools/fetch_edexcel.py                # papers, mark schemes, reports (June 2019 – June 2025)
python tools/past.py --crops --pdfdata     # split every paper into questions; crops + print data (always pass both flags)
python build.py                            # whole site (add --no-pdf for a fast HTML-only build)
```

Preview: the `edxgeog-site` launch configuration (port 8802).

## What is where

- `bank/topics.py` – 12 sections, 35 topics: Paper 1 (tectonics, landscapes options, water, carbon), Paper 2 (globalisation, regeneration/diverse places, superpowers, migration/health options), Paper 3 synoptic themes and skills.
- `bank/q_paper1.py`, `q_paper2_3.py` – practice questions with levels mark schemes (AO1/AO2/AO3).
- `bank/notes_geog.py` – notes, case studies, quick checks.
- `tools/past.py` – Edexcel splitter: bold number, "(a)"/"(i)", "(n)" marks, "(Total for Question N = M marks)".
- `gen/mocks.py` – section templates built to each paper (Paper 3 = one synoptic investigation). Resource booklets are not public.

Real Pearson papers, mark schemes and reports are © Pearson and linked for private revision; everything else is original.
