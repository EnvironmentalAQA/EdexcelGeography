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

## Old-specification papers

Questions from the Edexcel GCE Geography (6GE01-6GE03, 2014-2016) papers that still test the current specification sit beside the current ones:
on the topic pages, in an "Older specification papers" section of past.html with one page per paper in `site/old/`,
and in the paper builder (its old-specification select: current papers first, old ones fill gaps, by default).
The old PDFs are linked at their source, not copied. Pearson no longer hosts these question papers, so they come from the exampaperspractice.co.uk mirror; their Resource Booklet is printed at the back, and each question's figures are added to its crop (BOOKLET).

```
python tools/fetch_legacy.py              # download the old papers + mark schemes listed in bank/legacy_spec.py (official-papers/legacy/)
python tools/legacy.py                    # split them into questions -> data/legacy_raw.json
python tools/legacy.py --crops --pdfdata  # question / mark-scheme crops + print data
python build.py                           # gen/legacy.py matches each question to the current topics
```

`bank/legacy_spec.py` holds the sources, OFFSPEC patterns (content no longer on the specification, always left out),
UNIT_TOPICS (the current topics each old unit fed) and keyword tweaks; a question is kept only when most of its marks
match a current topic. Papers whose marks do not add up, or whose mark scheme cannot be matched, are skipped.

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.
