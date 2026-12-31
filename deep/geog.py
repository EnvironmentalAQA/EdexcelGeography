"""A* deep dives for Edexcel A-level Geography (9GE0): systems diagrams, landform sequences and a 12-mark assessment."""
from _svg import *

# ---------------------------------------------------------------- drainage basin system
DB = svg(820, 420,
    text(410, 22, "The drainage basin as an open system", 15, weight="700"),
    box(410, 70, 220, 40, "INPUT: precipitation", "blue", 13, hl="1"),
    box(150, 150, 170, 40, "Interception store", "teal", 12, s=2, hl="2"),
    box(410, 160, 170, 40, "Surface store", "teal", 12, s=2, hl="2"),
    box(410, 250, 170, 40, "Soil water store", "teal", 12, s=3, hl="3"),
    box(410, 340, 170, 40, "Groundwater store", "teal", 12, s=4, hl="4"),
    box(690, 300, 170, 44, "OUTPUT: river|channel flow", "blue", 12, s=5, hl="5"),
    box(690, 90, 170, 44, "OUTPUTS: evaporation,|transpiration", "orange", 12, s=5),
    g(line(330, 80, 200, 130, "blue"), text(240, 96, "precipitation", 11, fill=C["blue"]), line(150, 170, 330, 160, "blue"),
      text(230, 182, "throughfall / stemflow", 11, fill=C["blue"]), s=2),
    g(line(410, 180, 410, 230, "blue"), text(452, 205, "infiltration", 11, "start", fill=C["blue"], weight="700"), s=3),
    g(line(495, 160, 605, 290, "blue"), text(548, 210, "overland flow", 11, "start", fill=C["blue"], weight="700"), s=3),
    g(line(410, 270, 410, 320, "blue"), text(452, 295, "percolation", 11, "start", fill=C["blue"], weight="700"),
      line(495, 250, 605, 300, "blue"), text(548, 262, "throughflow", 11, "start", fill=C["blue"], weight="700"), s=4),
    g(line(495, 340, 605, 312, "blue"), text(548, 350, "groundwater flow (baseflow)", 11, "start", fill=C["blue"], weight="700"), s=4),
    g(line(235, 140, 605, 95, "orange", dash="5 4"), line(495, 245, 605, 100, "orange", dash="5 4"), s=5),
    mover("M410,90 L410,160 L410,250 L410,340 L605,312", "blue", 6, 5, s="4-5"),
)
DB_CAPS = [
    "<b>Input:</b> precipitation (rain, snow, hail). Its type, intensity and duration control how quickly water reaches the river.",
    "Vegetation <b>intercepts</b> some rain (stored on leaves, later evaporated); the rest reaches the ground as throughfall and stemflow.",
    "Water <b>infiltrates</b> into the soil if the soil is unsaturated and permeable; otherwise it runs off as <b>overland flow</b>, the fastest route to the river.",
    "Water moves through the soil as <b>throughflow</b>, or <b>percolates</b> to groundwater (aquifers), which feeds the river slowly as <b>baseflow</b>.",
    "<b>Outputs:</b> channel flow (discharge) and evapotranspiration. Because it gains and loses energy and matter across its boundary, the basin is an <b>open system</b>.",
]

# ---------------------------------------------------------------- storm hydrograph
def hx(h):
    return 90 + h * 11


def hy(q):
    return 330 - q * 9


Q = [(0, 4), (6, 4), (10, 4.5), (14, 8), (18, 16), (22, 24), (24, 26), (27, 24), (32, 18), (40, 11), (50, 7), (60, 5), (64, 4.8)]
HYD = svg(820, 400,
    axes(90, 330, 790, 40, "time from start of rainfall / hours", "discharge / cumecs", [(hx(h), str(h)) for h in range(0, 61, 12)], [(hy(q), str(q)) for q in (0, 10, 20, 30)]),
    *[f'<rect x="{hx(h) + 1}" y="40" width="{hx(2) - hx(0) - 2}" height="{mm * 9}" fill="#3b82f6" fill-opacity=".5"/>' for h, mm in ((2, 3), (4, 8), (6, 10), (8, 6), (10, 2))],
    text(hx(13), 50, "rainfall (bars, mm)", 12, "start", fill=C["blue"], weight="700"),
    path(smooth([(hx(h), hy(q)) for h, q in Q]), "red", 3.5),
    path(f"M{hx(0)},{hy(4)} L{hx(14)},{hy(4.3)} Q{hx(30)},{hy(5)} {hx(64)},{hy(4.8)}", "grey", 2, dash="6 4"), text(hx(58), hy(3.2), "baseflow", 12, fill=C["grey"]),
    line(hx(7), 140, hx(24), 140, "purple", 2, both=True), text(hx(15.5), 128, "lag time 17 h", 13, weight="700", fill=C["purple"]),
    line(hx(7), 130, hx(7), 140, "purple", 1, arrow=False, dash="3 3"), line(hx(24), 140, hx(24), hy(26), "purple", 1, arrow=False, dash="3 3"),
    text(hx(24), hy(26) - 14, "peak discharge", 12, weight="700", fill=C["red"]),
    text(hx(14) - 6, hy(14), "rising limb", 12, "end", weight="700", fill=C["red"]), text(hx(38) + 6, hy(14), "falling (recessional) limb", 12, "start", weight="700", fill=C["red"]),
)

# ---------------------------------------------------------------- headland erosion sequence
SEA = '<rect x="0" y="300" width="820" height="100" fill="#3b82f6" fill-opacity=".25"/>'
LAND = "M0,120 L360,120 L420,130 L470,300 L0,300 Z"


def rock(d, **a):
    return path(d, "brown", 2, fill="#a0522d", fill_opacity=".55", **a)


HEAD = svg(820, 400,
    text(410, 22, "A headland seen from the sea", 15, weight="700"),
    g(rock("M80,120 L740,120 L740,300 L80,300 Z"), only="1"),
    g(line(410, 120, 410, 300, "ink", 2, arrow=False, dash="4 4"), text(425, 140, "joint / fault (line of weakness)", 12, "start", weight="700"), only="1 2"),
    g(rock("M80,120 L740,120 L740,300 L80,300 Z"), '<path d="M370,300 Q410,190 450,300 Z" fill="#1d2433" fill-opacity=".75"/>', text(410, 330, "cave", 14, weight="700"), only="2"),
    g(rock("M80,120 L740,120 L740,300 L80,300 Z"), '<path d="M340,300 Q410,150 480,300 Z" fill="var(--paper,#f7f5f0)"/>', text(410, 330, "arch", 14, weight="700"), only="3"),
    g(rock("M80,120 L340,120 L360,300 L80,300 Z"), rock("M480,120 L740,120 L740,300 L470,300 Z"), rock("M385,150 L445,150 L452,300 L378,300 Z"), text(460, 330, "stack", 14, weight="700"), only="4"),
    g(rock("M80,140 L320,140 L345,300 L80,300 Z"), rock("M520,140 L740,140 L740,300 L500,300 Z"), rock("M428,262 L478,262 L486,300 L424,300 Z"), text(455, 330, "stump", 14, weight="700"), only="5"),
    SEA,
    g(*[mover(f"M{x},360 L{x},300 L{x},360", "blue", 5, 1.6) for x in (380, 410, 440)], only="2 3"),
)
HEAD_CAPS = [
    "Waves refract onto a headland, concentrating energy on it. Erosion exploits a <b>line of weakness</b> such as a joint or fault.",
    "<b>Hydraulic action</b> (air compressed in cracks) and <b>abrasion</b> (rocks thrown against the cliff) widen the crack at the base into a <b>cave</b>.",
    "Caves on either side meet, or one cuts right through, forming an <b>arch</b>. Sub-aerial weathering (freeze-thaw, salt) weakens the roof from above.",
    "The arch roof collapses under gravity (mass movement), leaving an isolated <b>stack</b> (e.g. Old Harry, Dorset).",
    "Erosion at the base of the stack undercuts it until it collapses into a <b>stump</b>, often covered at high tide.",
]

# ---------------------------------------------------------------- carbon cycle stores and fluxes (approximate, GtC)
CC = svg(820, 400,
    box(410, 50, 220, 50, "Atmosphere ≈ 870 GtC", "grey", 14),
    box(130, 210, 200, 56, "Terrestrial biosphere|(plants) ≈ 550 GtC", "green", 12),
    box(130, 330, 200, 50, "Soils ≈ 1,500–2,400 GtC", "brown", 12),
    box(680, 210, 210, 56, "Oceans ≈ 38,000 GtC|(mostly deep ocean)", "blue", 12),
    box(410, 340, 220, 56, "Fossil fuels ≈ 1,000 GtC|(lithosphere: far larger)", "ink", 12),
    line(200, 180, 320, 78, "green", 2.5), text(225, 120, "photosynthesis ≈ 120", 11, "end", fill=C["green"], weight="700"),
    line(330, 70, 230, 180, "orange", 2.5), text(300, 140, "respiration + decay ≈ 120", 11, "start", fill=C["orange"], weight="700"),
    line(600, 182, 500, 78, "blue", 2.5), line(510, 70, 620, 182, "blue", 2.5), text(600, 120, "ocean exchange ≈ 80–90 each way", 11, "start", fill=C["blue"], weight="700"),
    line(130, 240, 130, 302, "brown", 2.5), text(140, 272, "dead organic matter, litter", 11, "start", fill=C["brown"], weight="700"),
    line(410, 310, 410, 78, "red", 3.5), text(420, 210, "fossil fuel combustion ≈ 10", 12, "start", fill=C["red"], weight="700"),
    text(410, 392, "Approximate values (GtC stores, GtC per year fluxes) from IPCC AR6; figures vary between sources.", 11, cls="mu"),
)

DEEP = [
    dict(topic="water-cycle", title="The drainage basin system and storm hydrographs",
         intro="High-level answers explain <b>why</b> water takes a particular pathway and link that to the <b>shape of the hydrograph</b>.",
         blocks=[
             ("anim", "Water moving through a drainage basin", DB, DB_CAPS),
             ("fig", HYD, "A storm hydrograph. Lag time is measured from peak rainfall to peak discharge."),
             ("table", ["Factor", "Flashy hydrograph (short lag, high peak)", "Subdued hydrograph (long lag, low peak)"], [
                 ["Rock", "Impermeable (clay, granite)", "Permeable (chalk, sandstone)"],
                 ["Soil", "Saturated, compacted or thin", "Deep, dry, porous"],
                 ["Vegetation", "Little (deforested, winter)", "Dense forest: interception and uptake"],
                 ["Basin shape and slopes", "Circular, steep, high drainage density", "Elongated, gentle"],
                 ["Land use", "Urban: impermeable surfaces, drains", "Rural, with floodplain storage"],
             ]),
             ("tip", "Use <b>specific process language</b> in every link: “urban areas increase overland flow because tarmac reduces infiltration, and drains speed water to the channel, shortening lag time”."),
             ("pitfalls", ["Calling the drainage basin a closed system (the global hydrological cycle is closed; a basin is open).", "Measuring lag time from the start of the rain rather than peak rainfall.", "Listing factors without linking them to processes."]),
             ("check", [("Why might a hydrograph after a second storm a day later be flashier?", "Antecedent conditions: soils are already saturated from the first storm, so infiltration is low and overland flow high.")]),
         ]),
    dict(topic="coast-landforms", title="Headland erosion: crack to stump",
         intro="Landform sequences need <b>named processes at each stage</b>. Step through the sequence, then practise the six-mark explanation.",
         blocks=[
             ("anim", "Erosion of a headland", HEAD, HEAD_CAPS),
             ("model", "Explain the formation of a stack. [6 marks]", 6, [
                 "Wave refraction concentrates wave energy on headlands, especially in high-energy (destructive) wave environments.",
                 "Lines of weakness (joints, faults, bedding planes) are exploited by hydraulic action, as air and water are forced into cracks under pressure.",
                 "Abrasion by sediment hurled at the cliff base enlarges the crack into a cave.",
                 "The cave is eroded through the headland (or meets one on the other side) to form an arch.",
                 "The arch roof is weakened by sub-aerial processes (freeze-thaw, salt weathering) and erosion at its base, and collapses.",
                 "This leaves an isolated pillar of rock: a stack. Named example, e.g. Old Harry, Dorset (chalk).",
             ]),
             ("pitfalls", ["Describing the sequence without naming processes.", "Confusing weathering (in situ) with erosion (involves movement).", "No located example."]),
         ]),
    dict(topic="carbon-cycle", title="Carbon stores and fluxes: the big picture",
         intro="Use numbers. Saying the ocean is the largest store, and that fossil fuel combustion is a <b>small flux that is not balanced</b>, is what lifts an answer.",
         blocks=[
             ("fig", CC, "The fast carbon cycle, simplified. Arrows show annual fluxes between stores."),
             ("steps", [
                 ("Balance", "Natural fluxes (photosynthesis vs respiration, ocean uptake vs release) roughly balance over time."),
                 ("Imbalance", "Combustion moves carbon from the slow (geological) cycle into the fast cycle at about 10 GtC per year, much faster than natural sequestration can return it, so atmospheric CO₂ rises."),
                 ("Sinks", "Oceans and land absorb roughly half of human emissions; ocean uptake causes <b>acidification</b>, threatening shell-forming organisms."),
                 ("Feedbacks", "Warming thaws permafrost, releasing CO₂ and methane: a <b>positive feedback</b>."),
             ]),
             ("pitfalls", ["Calling the atmosphere the largest store.", "Treating sequestration and storage as the same thing.", "Using figures without units (GtC vs GtC per year)."]),
         ]),
    dict(topic="tect-management", title="A 12-mark assessment, annotated",
         intro="12-mark “Assess” questions (the longest you get on tectonics) reward a <b>sustained argument</b>: each paragraph weighs evidence and ends with a judgement that builds to the conclusion.",
         blocks=[
             ("flow", ["Hazard (magnitude, type)", "×", "Vulnerability (poverty, governance, preparedness)", "÷", "Capacity to cope", "=", "Risk and impact"]),
             ("essay", "Assess the extent to which the impacts of tectonic hazards are determined more by governance than by hazard magnitude. [12]", [
                 ("Disaster impact reflects the interaction of a physical hazard with a vulnerable population (the Pressure and Release model). This essay argues that, although magnitude sets the upper limit of possible damage, governance largely decides how much of that potential is realised, especially for loss of life.",
                  "<b>Introduction:</b> defines the key idea, uses a model, and states a clear line of argument immediately."),
                 ("Comparing the Haiti (2010, Mw 7.0) and Chile (2010, Mw 8.8) earthquakes supports the view. Chile's event released hundreds of times more energy, yet killed about 525 people against estimates of 160,000+ in Haiti. Chile enforced building codes and had effective emergency services; Haiti had weak governance, unregulated construction and limited capacity. Governance, not magnitude, explains the difference in deaths.",
                  "<b>AO2 application with precise, comparative evidence</b> and a mini-judgement at the end of the paragraph."),
                 ("However, magnitude and hazard type still matter. The 2011 Tōhoku tsunami overwhelmed sea walls in Japan, one of the best-governed and best-prepared countries, killing about 18,000. Extreme magnitudes can exceed any level of preparedness.",
                  "<b>Counter-argument:</b> a strong case against the view, so the judgement is balanced rather than one-sided."),
                 ("Governance also shapes economic impacts differently. High-income, well-governed countries often have the greatest economic losses in absolute terms (Tōhoku, about $235bn) because of valuable infrastructure, while insurance and reconstruction capacity shorten recovery. So governance reduces deaths more than it reduces economic cost.",
                  "<b>Nuanced evaluation:</b> distinguishes types of impact (social vs economic), which is what separates Level 3 from Level 2."),
                 ("Overall, governance is the more important factor for human impacts in most events, because it determines vulnerability and capacity to cope; magnitude is decisive only at the extremes, and economic impacts depend partly on wealth. The view is therefore largely, but not entirely, valid.",
                  "<b>Conclusion:</b> a substantiated, qualified judgement that answers the question exactly."),
             ], "Level 3 (9–12): detailed, accurate knowledge (AO1) applied to produce a full, coherent and well-evidenced argument with a balanced, supported conclusion (AO2)."),
             ("pitfalls", ["Describing case studies without using them to answer the question.", "A conclusion that just summarises.", "Imprecise figures (“loads of people died”)."]),
         ]),
]
