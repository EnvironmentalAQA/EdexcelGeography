"""Download every public Pearson Edexcel A level Geography (9GE0) question paper, mark scheme and examiners' report
(Principal Examiner Feedback) and the specification into official-papers/.

Pearson's course-materials page builds its list in the browser; the public 9GE0 file names it lists (June 2018 to
June 2025, October 2020 and October/November 2021) are copied below.  June 2026 is behind the secure login.  The
resource booklets that go with the papers (and the whole of Paper 3's booklet) are not in the public list, except
June 2019 Paper 1, published as one combined file.

Papers: 01 (physical geography, 105 marks, 2 h 15), 02 (human geography, 105 marks, 2 h 15), 03 (synoptic investigation
of a geographical issue, 70 marks, 2 h 15).  Clean names:  EDX-9GE0-{01|02|03}-{QP|MS|ER}-{JUN18..JUN25|OCT20|OCT21}.pdf

Usage: python tools/fetch_edexcel.py    (re-runnable)
"""
import os, re, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "official-papers")
BASE = "https://qualifications.pearson.com/content/dam/pdf/A-Level/Geography/2016/Exam-materials/"
SPEC = "https://qualifications.pearson.com/content/dam/pdf/A%20Level/Geography/2016/Specification%20and%20sample%20assessments/A-level-Geography-Specification.pdf"
UA = {"User-Agent": "Mozilla/5.0"}
FILES = """
9ge0-03-que-20250607 9ge0-02-que-20250523 9ge0-01-que-20250514 9ge0-03-rms-20250814 9ge0-02-rms-20250814 9ge0-01-rms-20250814
9ge0-03-pef-20250814 9ge0-02-pef-20250814 9ge0-01-pef-20250814
9ge0-03-que-20240611 9ge0-02-que-20240604 9ge0-01-que-20240517 9ge0-03-rms-20240815 9ge0-02-rms-20240815 9ge0-01-rms-20240815
9ge0-03-pef-20240815 9ge0-02-pef-20240815 9ge0-01-pef-20240815
9ge0-03-que-20230613 9ge0-02-que-20230607 9ge0-01-que-20230518 9ge0-03-rms-20230817 9ge0-02-rms-20230817 9ge0-01-rms-20230817
9ge0-03-pef-20230817 9ge0-02-pef-20230817 9ge0-01-pef-20230817
9ge0-03-que-20220618 9ge0-02-que-20220609 9ge0-01-que-20220528 9ge0-03-rms-20220818 9ge0-02-rms-20220818 9ge0-01-rms-20220818
9ge0-03-pef-20220818 9ge0-02-pef-20220818 9ge0-01-pef-20220818
9GE0_03_que_20211020 9ge0-02-que-20211013 9ge0-01-que-20211122 9GE0_03_rms_20211216 9ge0-02-rms-20211216 9GE0_01_rms_20211216
9ge0-03-pef-20211216 9GE0_02_pef_20211216 9GE0_01_pef_20211216
9GE0_03_que_20201021 9GE0_02_que_20201014 9GE0_01_que_20201007 9GE0_03_msc_20201217 9GE0_02_msc_20201217 9GE0_01_msc_20201217
9GE0_03_pef_20201217 9GE0_02_pef_20201217 9ge0-01-pef-20201217
9GE0_03_que_20190614 9GE0_02_que_20190607 combined-qp-rb9GE01-1906 9GE0_03_rms_20190815 9GE0_02_rms_20190815 9GE0_01_rms_20190815
9GE0_03_pef_20190815 9GE0_02_pef_20190815 9ge0-01-pef-20190815
9GE0_03_que_20180615 9GE0_02_que_20180609 9GE0_01_que_20180606 9GE0_03_rms_20180815 9GE0_01_rms_20180815 9GE0_02_msc_20180815
9GE0_03_pef_20180815 9GE0_02_pef_20180815 9GE0_01_pef_20180815
""".split()


def clean_name(f):
    if f == "combined-qp-rb9GE01-1906":
        return "EDX-9GE0-01-QP-JUN19.pdf"
    m = re.match(r"9ge0[-_](0[123])[-_](que|rms|msc|pef)[-_](\d{4})(\d\d)\d\d$", f, re.I)
    if not m:
        return None
    paper, kind, year, month = m.group(1), m.group(2).lower(), m.group(3), int(m.group(4))
    kind = {"que": "QP", "rms": "MS", "msc": "MS", "pef": "ER"}[kind]
    if kind == "QP":
        series = ("OCT" if month in (10, 11) else "JUN") + year[2:]
    else:                                   # mark schemes and reports come out in August (June) or December (October)
        series = ("OCT" if month == 12 else "JUN") + year[2:]
    return f"EDX-9GE0-{paper}-{kind}-{series}.pdf"


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = [{"name": clean_name(f), "url": BASE + f + ".pdf"} for f in FILES if clean_name(f)]
    rows.append({"name": "EDX-9GE0-SPEC.pdf", "url": SPEC})
    for r in rows:
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 10000:
            continue
        try:
            data = get(r["url"])
        except Exception as e:
            print("  ! failed:", r["name"], e)
            continue
        if not data.startswith(b"%PDF") and "_" in r["url"].rsplit("/", 1)[1]:
            # Pearson serves some files only under the lower-case, hyphenated name (9ge0-02-que-20211013.pdf)
            alt = r["url"].rsplit("/", 1)
            alt = alt[0] + "/" + alt[1].lower().replace("_", "-")
            try:
                data = get(alt)
                if data.startswith(b"%PDF"):
                    r["url"] = alt
            except Exception:
                pass
        if not data.startswith(b"%PDF"):
            print("  ! not a PDF:", r["name"])
            continue
        open(path, "wb").write(data)
        print(f"  {r['name']:30s} {len(data) // 1024:6d} KB")
    json.dump(rows, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
