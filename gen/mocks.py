"""Assemble mock papers to the 9GE0 structure.

Each numbered question is built, as Pearson builds them, from parts of set sizes on one section's topics:
  Paper 1: Q1 Tectonic (4, 12) · Q2 Glaciated OR Q3 Coastal (6, 6, 8, 20 each, both printed) · Q4 Water cycle and carbon cycle (3, 6, 8, 12, 20)
  Paper 2: Q1 Globalisation (4, 12) · Q2 Superpowers (4, 12) · Q3 Regenerating OR Q4 Diverse Places (3, 6, 6, 20 each)
           · Q5 Health, Human Rights and Intervention OR Q6 Migration, Identity and Sovereignty (2, 2, 6, 8, 20 each)
  Paper 3: one synoptic investigation (a bank question of 70 marks with its own resource extracts).
Bank questions are single parts (kind "") of those sizes, or whole Paper 3 investigations (kind "synoptic").
Parts are chosen least-used first, spread over the section's topics, and every set is reproducible."""
import random
from collections import Counter
from dataclasses import replace
from bank.topics import BY_SLUG, PAPERS
from gen.model import Q

LAYOUT = {
    1: [("SECTION A · Tectonic Processes and Hazards", None, [((1,), (4, 12))]),
        ("SECTION B · Landscape Systems, Processes and Change – answer ONE question: EITHER Question 2 (Glaciated) OR Question 3 (Coastal)", "choice",
         [((2,), (6, 6, 8, 20)), ((3,), (6, 6, 8, 20))]),
        ("SECTION C · Physical Systems and Sustainability", None, [((4, 5), (3, 6, 8, 12, 20))])],
    2: [("SECTION A · Globalisation and Superpowers", None, [((6,), (4, 12)), ((9,), (4, 12))]),
        ("SECTION B · Shaping Places – answer ONE question: EITHER Question 3 (Regenerating Places) OR Question 4 (Diverse Places)", "choice",
         [((7,), (3, 6, 6, 20)), ((8,), (3, 6, 6, 20))]),
        ("SECTION C · Global Development and Connections – answer ONE question: EITHER Question 5 (Health, Human Rights and Intervention) OR "
         "Question 6 (Migration, Identity and Sovereignty)", "choice", [((10,), (2, 2, 6, 8, 20)), ((11,), (2, 2, 6, 8, 20))])],
}
TITLE = {1: "Tectonic Processes and Hazards", 2: "Glaciated Landscapes and Change", 3: "Coastal Landscapes and Change", 4: "Water and carbon",
         5: "Water and carbon", 6: "Globalisation", 7: "Regenerating Places", 8: "Diverse Places", 9: "Superpowers",
         10: "Health, Human Rights and Intervention", 11: "Migration, Identity and Sovereignty"}


def sec(q):
    return BY_SLUG[q.topic]["module"]


def eligible(q, paper):
    return sec(q) in PAPERS[paper]["sections"] and (paper == 3) == (q.kind == "synoptic")


def build_question(qid, secs, sizes, pool, rng, used):
    """One numbered question: a part of each size from the section's topics, least-used first, topics spread."""
    parts, picked, topics = [], [], Counter()
    for size in sizes:
        cands = [q for q in pool if sec(q) in secs and q.marks == size and q not in picked]
        if not cands:
            return None
        rng.shuffle(cands)
        cands.sort(key=lambda q: (used[q.id] + topics[q.topic] * 0.7 + rng.random() * 0.5))
        q = cands[0]
        picked.append(q)
        topics[q.topic] += 1
    for q in picked:
        used[q.id] += 1
    main = Counter(q.topic for q in picked).most_common(1)[0][0]
    figs = [f for q in picked for f in q.figs]
    return Q(qid, main, [replace(q.parts[0]) for q in picked], figs=figs, also=sorted({q.topic for q in picked} - {main}),
             title=TITLE[min(secs)], kind="")


def assemble(paper, n, questions, used, option=None, seed=0):
    rng = random.Random(1000 * paper + n + seed)
    pool = [q for q in questions if eligible(q, paper)]
    qs, sections, ok = [], [], True
    if paper == 3:
        syn = sorted(pool, key=lambda q: (used[q.id], q.id))
        if syn:
            pick = syn[(n - 1) % len(syn)] if all(used[q.id] for q in syn) else syn[0]
            used[pick.id] += 1
            qs = [pick]
        ok = bool(qs)
        sections = [("Synoptic investigation – use the resources and your own knowledge from across the course", 0)]
        printed = sum(q.marks for q in qs)
    else:
        num = 0
        for head, mode, specs in LAYOUT[paper]:
            sections.append((head, len(qs)))
            for secs, sizes in specs:
                num += 1
                q = build_question(f"P{paper}-{n:02d}-Q{num}", secs, sizes, pool, rng, used)
                if q is None:
                    ok = False
                    continue
                qs.append(q)
        printed = sum(q.marks for q in qs)
    d = round(sum(q.d * q.marks for q in qs) / (printed or 1))
    topics = sorted({t for q in qs for t in [q.topic] + q.also}, key=lambda t: BY_SLUG[t]["order"])
    return {"id": f"P{paper}-{n:02d}", "paper": paper, "n": n, "questions": qs, "mcqs": [], "essays": [],
            "marks": PAPERS[paper]["marks"] if ok else 0, "printed": printed, "sections": sections, "option": None,
            "d": max(1, min(5, d)), "topics": topics, "ok": ok}
