"""Old-specification papers that still test the current 9GE0 content.

The legacy Edexcel GCE Geography (examined to 2017) had four units: 6GE01 Global Challenges (World at Risk, Going
Global), 6GE02 Geographical Investigations (Extreme Weather, Crowded Coasts, Unequal Spaces, Rebranding Places),
6GE03 Contested Planet (energy, water, biodiversity, superpowers, development gap, technological fix + a pre-released
issue) and 6GE04 Geographical Research (one researched option).  Pearson no longer hosts the question papers; they come
from the exampaperspractice.co.uk mirror.  Topics 9GE0 dropped are filtered out by OFFSPEC, and each unit is matched
only within the 9GE0 topics it fed (UNIT_TOPICS).
"""
BOARD = "Edexcel"
SPEC = "9GE0"
OLD_SPEC = "Edexcel GCE Geography (to 2017)"
LAYOUT = "edexcel"
SOURCES = [
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/Mark-scheme-Unit-1-6GE01-June-2014.pdf", "6GE01", "MS", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/Question-paper-Unit-1-6GE01-June-2014.pdf", "6GE01", "QP", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6GE01_01_msc_20150812.pdf", "6GE01", "MS", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6GE01_01_que_20150512.pdf", "6GE01", "QP", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6GE01_01_rms_20160817.pdf", "6GE01", "MS", "JUN16"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6GE01_01_que_20160517.pdf", "6GE01", "QP", "JUN16"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/Mark-scheme-Unit-2-6GE02-June-2014.pdf", "6GE02", "MS", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/Question-paper-Unit-2-6GE02-June-2014.pdf", "6GE02", "QP", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6GE02_01_msc_20150812.pdf", "6GE02", "MS", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6GE02_01_que_20150515.pdf", "6GE02", "QP", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6GE02_01_rms_20160817.pdf", "6GE02", "MS", "JUN16"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6GE02_01_que_20160520.pdf", "6GE02", "QP", "JUN16"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/Mark-scheme-Unit-3-6GE03-June-2014.pdf", "6GE03", "MS", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/Question-paper-Unit-3-6GE03-June-2014.pdf", "6GE03", "QP", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6GE03_01_msc_20150812.pdf", "6GE03", "MS", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6GE03_01_que_20150615.pdf", "6GE03", "QP", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6GE03_01_rms_20160817.pdf", "6GE03", "MS", "JUN16"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6GE03_01_que_20160609.pdf", "6GE03", "QP", "JUN16"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/Mark-scheme-Unit-4-6GE04-June-2014.pdf", "6GE04", "MS", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/Question-paper-Unit-4-6GE04-June-2014.pdf", "6GE04", "QP", "JUN14"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6GE04_01_msc_20150812.pdf", "6GE04", "MS", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6GE04_01_que_20150619.pdf", "6GE04", "QP", "JUN15"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6GE04_01_rms_20160817.pdf", "6GE04", "MS", "JUN16"),
    ("url", "https://www.exampaperspractice.co.uk/wp-content/uploads/2021/07/6GE04_01_que_20160616.pdf", "6GE04", "QP", "JUN16"),
]
UNITS = {
    "6GE01": "Unit 1 · Global Challenges",
    "6GE02": "Unit 2 · Geographical Investigations",
    "6GE03": "Unit 3 · Contested Planet",
    "6GE04": "Unit 4 · Geographical Research",
}
OFFSPEC = [
    r"biodiversity|ecosystem (goods|services)|biodiversity hotspot|biome",
    r"technological fix|appropriate technology|technological leapfrog|digital divide",
    r"life on the margins|food (supply|security|insecurity)|desertification|dryland",
    r"consuming the rural landscape|rural leisure|tourism|national parks?\b|honeypot",
    r"hurricane|tropical (cyclone|storm|revolving)|tornado|typhoon",
    r"pre-release|advance information",          # Unit 3 Section B rests on the pre-released issue
    r"pollution and human health|world of cultural diversity|cultural diversity",
]
UNIT_TOPICS = {
    "6GE01": ["tect-", "carbon-futures", "water-deficit-surplus", "glob-", "mig-", "div-population", "health-development"],
    "6GE02": ["water-deficit-surplus", "coast-", "regen-", "div-"],
    "6GE03": ["energy-security", "water-insecurity", "super-", "health-", "glob-", "carbon-futures"],
    "6GE04": ["tect-", "glac-"],
}
BOOKLET = True      # the mirror's question papers carry the Resource Booklet at the back: figures join their questions
# Option headings close the question before them (else "Biodiversity under Threat" reads as part of the water question)
HEADINGS = (r"^(SECTION [AB]\b|World at Risk|Going Global|Extreme Weather|Crowded Coasts|Unequal Spaces|Rebranding Places|Energy Security|"
            r"Water Conflicts|Biodiversity [Uu]nder Threat|Superpower Geographies|Bridging the Development Gap|The Technological Fix\??)\s*$")
DROP_Q = {"6GE03": [6]}   # Section B: the synoptic question on that year's pre-released issue
# Old-paper keyword fixes: the 9GE0 lists lean on each paper's own context ("manag", "adapt", "bar", "arch" match
# climate, development and research questions in the old mixed-hazard and option papers)
_TEC = r"earthquake|volcan|tsunami|tectonic|seismic|eruption|lahar|pyroclastic"
REPLACE_KW = {
    "tect-risk": [(r"plate|boundary|subduction|convection|slab pull|sea-floor|hotspot|benioff", 5), (_TEC, 4), (r"liquefaction", 5)],
    "tect-disasters": [(_TEC, 3), (r"vulnerab|resilien|par model|pressure and release|risk equation", 4),
                       (r"hazard profile|magnitude|speed of onset|mercalli|richter|moment magnitude|\bvei\b", 5)],
    "tect-management": [(_TEC, 3), (r"hazard management cycle|park model|aseismic|predict(ing|ion)? (of )?(earthquakes|eruptions)|warning systems?", 6)],
    "coast-landforms": [(r"littoral|concordant|discordant|cliff profile|lithology|coast(al|line)?\b", 5),
                        (r"hydraulic action|abrasion|attrition|wave-cut|\bstacks?\b|\barch(es)?\b|\bcaves?\b|\bnotch", 6),
                        (r"longshore|\bspits?\b|\bbars?\b|tombolo|salt marsh|sand dunes?|\bbeach|sediment cell|swash|backwash", 6)],
    "super-impacts": [(r"\bigos?\b|\bnato\b|united nations|\bwto\b|\bimf\b|veto|superpower|geopolitic", 5)],
}
EXTRA_KW = {
    "div-population": [(r"fertility|birth rate|death rate|ageing|age groups?|aged over|dependency ratio|population (change|growth|structure)", 6)],
    "water-deficit-surplus": [(r"extreme weather|heatwave|wildfire|floods?\b|flooding|drought", 5)],
    "water-insecurity": [(r"water (supply|supplies|demand|availability|cost|conflicts?|security)", 6)],
    "energy-security": [(r"\benergy\b", 5)],
    "health-development": [(r"development gap|human development|\bhdi\b|poverty|\baid\b", 5)],
    "regen-": [(r"rebrand|regenerat|deprivation|unequal spaces|inequalit", 5)],
}

# On the current specification, but just under the wording threshold
KEEP = {"L-6GE01-JUN15-08": "tect-risk", "L-6GE01-JUN16-02": "tect-risk", "L-6GE01-JUN16-03": "energy-security"}      # id -> topic when none is close
