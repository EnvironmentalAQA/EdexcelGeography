"""Pearson Edexcel A level Geography (9GE0) topic tree, from the specification (Issue 4).

Papers (the NEA independent investigation, 20%, is not covered):
  9GE0/01 (105 marks, 2 h 15): A Tectonic Processes and Hazards (16); B Landscape Systems – Glaciated OR Coastal Landscapes
          and Change (40); C Physical Systems and Sustainability – The Water Cycle and Water Insecurity, The Carbon Cycle and
          Energy Security (49)
  9GE0/02 (105 marks, 2 h 15): A Globalisation (16) and Superpowers (16); B Shaping Places – Regenerating OR Diverse Places (35);
          C Global Development and Connections – Health, Human Rights and Intervention OR Migration, Identity and Sovereignty (38)
  9GE0/03 (70 marks, 2 h 15): a synoptic investigation of a geographical issue from a resource booklet, linking the
          compulsory content through players, attitudes and actions, and futures and uncertainties.
`kw` (regex, weight) pairs sort the real Pearson questions into topics within the section they were printed in.
"""

SECTIONS = [
    {"n": 1, "name": "Tectonic Processes and Hazards", "short": "Tectonics", "papers": (1,), "letter": "Topic 1", "group": "Paper 1"},
    {"n": 2, "name": "Glaciated Landscapes and Change", "short": "Glaciated", "papers": (1,), "letter": "Topic 2A", "group": "Paper 1", "option": "GLAC"},
    {"n": 3, "name": "Coastal Landscapes and Change", "short": "Coastal", "papers": (1,), "letter": "Topic 2B", "group": "Paper 1", "option": "COAST"},
    {"n": 4, "name": "The Water Cycle and Water Insecurity", "short": "Water cycle", "papers": (1,), "letter": "Topic 5", "group": "Paper 1"},
    {"n": 5, "name": "The Carbon Cycle and Energy Security", "short": "Carbon cycle", "papers": (1,), "letter": "Topic 6", "group": "Paper 1"},
    {"n": 6, "name": "Globalisation", "short": "Globalisation", "papers": (2,), "letter": "Topic 3", "group": "Paper 2"},
    {"n": 7, "name": "Regenerating Places", "short": "Regenerating", "papers": (2,), "letter": "Topic 4A", "group": "Paper 2", "option": "REGEN"},
    {"n": 8, "name": "Diverse Places", "short": "Diverse", "papers": (2,), "letter": "Topic 4B", "group": "Paper 2", "option": "DIV"},
    {"n": 9, "name": "Superpowers", "short": "Superpowers", "papers": (2,), "letter": "Topic 7", "group": "Paper 2"},
    {"n": 10, "name": "Health, Human Rights and Intervention", "short": "Health and rights", "papers": (2,), "letter": "Topic 8A", "group": "Paper 2", "option": "HEALTH"},
    {"n": 11, "name": "Migration, Identity and Sovereignty", "short": "Migration", "papers": (2,), "letter": "Topic 8B", "group": "Paper 2", "option": "MIG"},
    {"n": 12, "name": "Synoptic investigation and geographical skills", "short": "Synoptic and skills", "papers": (3,), "letter": "Paper 3", "group": "Paper 3"},
]
MODULES = SECTIONS
OPTIONS = {s["option"]: s["n"] for s in SECTIONS if s.get("option")}
OPTION_NAME = {s["option"]: s["name"] for s in SECTIONS if s.get("option")}
OPTION_GROUP = {}
# heading text in the papers -> the sections a question there can test
HEADING = {"Tectonic": (1,), "Glaciated": (2,), "Coastal": (3,), "Physical Systems": (4, 5), "Water Cycle": (4,), "Carbon": (5,),
           "Regenerating": (7,), "Diverse": (8,), "Health": (10,), "Migration": (11,), "Superpower": (9,), "Globalisation / Superpowers": (6, 9)}

PAPERS = {
    1: {"code": "9GE0/01", "name": "Paper 1", "long": "Physical geography", "marks": 105, "time": "2 hours 15 minutes", "minutes": 135,
        "sections": (1, 2, 3, 4, 5), "layout": "A Tectonic Processes and Hazards (16); B Glaciated OR Coastal Landscapes (40); "
                                               "C The Water Cycle and the Carbon Cycle (49)."},
    2: {"code": "9GE0/02", "name": "Paper 2", "long": "Human geography", "marks": 105, "time": "2 hours 15 minutes", "minutes": 135,
        "sections": (6, 7, 8, 9, 10, 11), "layout": "A Globalisation (16) and Superpowers (16); B Regenerating OR Diverse Places (35); "
                                                     "C Health, Human Rights and Intervention OR Migration, Identity and Sovereignty (38)."},
    3: {"code": "9GE0/03", "name": "Paper 3", "long": "Synoptic investigation of a geographical issue", "marks": 70, "time": "2 hours 15 minutes",
        "minutes": 135, "sections": (12, 1, 4, 5, 6, 9), "layout": "One geographical issue from a resource booklet; six questions (4, 8, 8, 8, 18, 24 marks) "
                                                                    "linking players, attitudes and actions, and futures and uncertainties."},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]
REQUIRED_PRACTICALS = []

_T = [
    ("1.1", "tect-risk", "Why some locations are more at risk from tectonic hazards", 1,
     "Global distribution of tectonic hazards and plate boundaries; theory of plate tectonics (mantle convection, slab pull, sea-floor spreading); "
     "physical processes behind earthquakes, volcanoes and tsunamis; secondary hazards (liquefaction, landslides).",
     [(r"plate|boundary|subduction|convection|slab pull|sea-floor|hotspot|benioff", 5), (r"earthquake|volcan|tsunami|eruption|lava|pyroclastic|lahar", 3), (r"liquefaction|landslide", 5), (r"distribution", 3)]),
    ("1.2", "tect-disasters", "Why some tectonic hazards become disasters", 1,
     "Hazard, vulnerability, resilience and disaster (PAR model, hazard-risk equation); hazard profiles (magnitude, speed of onset, duration, frequency); "
     "measuring hazards (Mercalli, moment magnitude, VEI); development and governance as factors in vulnerability; impacts in contrasting settings.",
     [(r"vulnerab|resilien|disaster|par model|pressure and release|risk equation", 6), (r"hazard profile|magnitude|frequency|speed of onset|mercalli|richter|moment magnitude|\bvei\b", 6),
      (r"development|governance|corruption|deaths|impact|economic loss", 3)]),
    ("1.3", "tect-management", "Managing tectonic hazards", 1,
     "Trends in tectonic disasters; prediction and forecasting; the hazard management cycle and Park model; mitigation (land-use zoning, aseismic "
     "buildings, defences) and adaptation; the role of governments, NGOs, insurance and communities.",
     [(r"manag|mitigat|adapt|predict|forecast|warning|hazard management cycle|park model|land-use|aseismic|insurance|preparedness|recovery", 5), (r"trend", 4)]),
    ("2A.1", "glac-past-present", "Glaciation past and present", 2,
     "Causes of long- and short-term climate change (Milankovitch cycles, solar output, volcanic activity); the distribution of present and past "
     "glaciers (Pleistocene, Loch Lomond Stadial); periglacial processes and landforms (permafrost, patterned ground, pingos).",
     [(r"milankovitch|pleistocene|loch lomond|ice age|climate change", 6), (r"periglacial|permafrost|pingo|patterned ground|solifluction|ice wedge|active layer", 7), (r"distribution|extent", 3)]),
    ("2A.2", "glac-processes", "Glacial processes and landforms", 2,
     "Glacier mass balance and the glacial system; warm- and cold-based glaciers and their movement; erosion (plucking, abrasion) and erosional "
     "landforms (corries, arêtes, troughs); deposition and depositional and fluvioglacial landforms (moraines, drumlins, eskers, kames, outwash).",
     [(r"mass balance|accumulation|ablation|budget|system", 6), (r"warm-based|cold-based|basal sliding|internal deformation|regelation", 7),
      (r"corrie|cirque|arête|trough|hanging valley|roche moutonn|plucking|abrasion", 6), (r"moraine|drumlin|esker|kame|outwash|till|erratic|fluvioglacial|lodgement", 6)]),
    ("2A.3", "glac-threats", "Glaciated landscapes: value, threats and management", 2,
     "The environmental, cultural and economic value of glaciated and periglacial landscapes; threats from climate change and human activity "
     "(tourism, resource extraction); management approaches and the role of players (e.g. Alaska, the Alps, Antarctica).",
     [(r"threat|tourism|resource extraction|mining|oil|pipeline|value|management|protect|sustainab|wilderness", 5), (r"antarctic|alaska|alps|svalbard", 4)]),
    ("2B.1", "coast-landforms", "Coastal systems and landforms", 2 + 1,
     "The littoral zone and coastal classification (rocky, sandy, estuarine; concordant and discordant); geology and cliff profiles; marine erosion "
     "(hydraulic action, abrasion) and erosional landforms; transport (longshore drift) and depositional landforms (spits, bars, tombolos, salt marshes, dunes).",
     [(r"littoral|concordant|discordant|geology|cliff profile|lithology", 6), (r"hydraulic action|abrasion|attrition|wave-cut|stack|arch|cave|notch", 6),
      (r"longshore|spit|bar|tombolo|salt marsh|sand dune|beach|sediment cell|swash|backwash", 6)]),
    ("2B.2", "coast-risk", "Coastal processes and risk", 3,
     "Weathering and mass movement on coasts; sediment cells and budgets; sea-level change (eustatic, isostatic, tectonic) and emergent and "
     "submergent landforms; coastal flooding and storm surges; rapid erosion and its risks to communities.",
     [(r"sea level|eustatic|isostatic|emergent|submergent|raised beach|ria|fjord", 6), (r"storm surge|flood|erosion rate|retreat|risk|vulnerab", 5), (r"mass movement|slump|weathering|rockfall", 5)]),
    ("2B.3", "coast-management", "Managing coastal risk", 3,
     "Hard and soft engineering; shoreline management plans and integrated coastal zone management (hold the line, managed realignment, no active "
     "intervention); cost-benefit analysis; impacts on communities and environmental refugees.",
     [(r"hard engineering|soft engineering|sea wall|groyne|revetment|rock armour|beach nourishment|managed realignment|hold the line|no active intervention", 7),
      (r"shoreline management|\bsmp\b|integrated coastal|iczm|cost-benefit", 7), (r"manag", 2)]),
    ("5.1", "water-cycle", "The global hydrological cycle and drainage basins", 4,
     "The global water cycle (stores, flows, the global water budget); the drainage basin as an open system (inputs, flows, outputs); water balance; "
     "river regimes and storm hydrographs; physical and human factors affecting the cycle.",
     [(r"hydrological cycle|water cycle|drainage basin|water budget|water balance|store|flux", 5), (r"hydrograph|regime|lag time|discharge|runoff|infiltration|throughflow|interception|evapotranspiration", 6)]),
    ("5.2", "water-deficit-surplus", "Drought, flooding and climate change", 4,
     "Deficits in the water cycle (meteorological and hydrological drought, El Niño and La Niña) and their impacts on ecosystems; surpluses (flooding, "
     "causes and impacts); the effects of climate change on the water cycle.",
     [(r"drought|el niño|el nino|la niña|la nina|enso|deficit", 7), (r"flood|surplus|precipitation intensity", 5), (r"climate change", 3)]),
    ("5.3", "water-insecurity", "Water insecurity", 4,
     "Causes of water insecurity (physical and economic scarcity, pollution, over-abstraction); impacts and conflicts over transboundary water; "
     "managing supply (hard engineering: dams, transfers, desalination) and sustainable approaches (water conservation, IWRM).",
     [(r"water insecurity|water scarcity|water stress|over-abstraction|aquifer|water conflict|transboundary", 7), (r"desalination|dam|water transfer|iwrm|conservation|recycling|water treaty", 6)]),
    ("6.1", "carbon-cycle", "The carbon cycle", 5,
     "Carbon stores and fluxes (geological, oceanic, terrestrial, atmospheric); the biological and physical pumps; the slow and fast carbon cycles; the "
     "greenhouse effect and the role of carbon in supporting life; human impacts (fossil fuels, land-use change).",
     [(r"carbon store|carbon flux|carbon cycle|sequestration|biological pump|carbon pump|photosynthesis|decomposition|weathering|outgassing", 6),
      (r"greenhouse|atmospheric carbon|ocean acidification|peat|forest", 4)]),
    ("6.2", "energy-security", "Energy security", 5,
     "Energy security and its components; energy mix and players (TNCs, OPEC, governments); unconventional fossil fuels (tar sands, shale gas, deep "
     "water oil) and their costs; renewable and alternative energy (nuclear, wind, biofuels); radical technologies (CCS).",
     [(r"energy security|energy mix|energy demand|opec|energy player|pipeline", 6), (r"tar sands|shale|fracking|deepwater|unconventional|biofuel|renewable|nuclear|wind|solar|carbon capture|\bccs\b", 6)]),
    ("6.3", "carbon-futures", "Climate change futures and mitigation", 5,
     "The implications of climate change for ecosystems, the hydrological cycle and people; uncertainty in projections (IPCC scenarios, feedbacks, "
     "tipping points); adaptation and mitigation strategies and global agreements (Paris Agreement, carbon taxes, re-wilding).",
     [(r"ipcc|scenario|feedback|tipping point|uncertain", 6), (r"mitigat|adapt|paris|kyoto|carbon tax|carbon trading|re-?wilding|afforestation", 6), (r"future|projection", 3)]),
    ("3.1", "glob-causes", "Causes of globalisation", 6,
     "Globalisation and its acceleration: technology, transport and communications (containerisation, the internet); political and economic decisions "
     "(free trade, WTO, IMF, World Bank, special economic zones); TNCs; measuring globalisation (KOF index, AT Kearney).",
     [(r"globalisation|global shift|tnc|transnational|containeris|internet|free trade|wto|imf|world bank|special economic zone|kof|outsourcing|offshoring", 5)]),
    ("3.2", "glob-impacts", "Impacts of globalisation", 6,
     "Winners and losers: global shift and deindustrialisation; development gap and inequality (Gini coefficient); international migration and "
     "the development of global hubs and megacities; cultural globalisation and its impacts on identity.",
     [(r"inequalit|gini|development gap|deindustrial|switched off|megacit|global hub|migration|cultural", 5)]),
    ("3.3", "glob-consequences", "Consequences and responses", 6,
     "Tensions created by globalisation (cultural erosion, environmental damage, social and political backlash); responses: localism, trade "
     "protection, fair trade, ethical consumption and sustainability.",
     [(r"localism|protectionism|fair trade|ethical|backlash|tension|sustainab|environmental consequence|cultural erosion|transition town", 6)]),
    ("4A.1", "regen-places", "Regenerating places: how places vary", 7,
     "Economic sectors and employment change; place profiles (economic, social, demographic, cultural); how places are shaped by flows of people, "
     "money, investment and ideas; lived experience and attachment to place.",
     [(r"place profile|employment|sector|deindustrialisation|economic change|lived experience|perception of place|flows", 5)]),
    ("4A.2", "regen-need", "Why regeneration may be needed", 7,
     "Economic and social inequalities (deprivation, IMD); stakeholders' views of change; rural and urban regeneration needs; government policies "
     "(infrastructure, rebranding).",
     [(r"deprivation|imd|inequalit|stakeholder|need for regeneration|unemployment|rural|urban decline", 5)]),
    ("4A.3", "regen-management", "Managing and evaluating regeneration", 7,
     "Regeneration and rebranding strategies (flagship projects, sport, culture, heritage, retail); the role of players (government, developers, "
     "communities); measuring success (economic, social, environmental indicators) and contested outcomes.",
     [(r"regenerat|rebrand|flagship|olympic|heritage|gentrif|success|evaluate|indicators|developer", 6)]),
    ("4B.1", "div-population", "Diverse places: population and identity", 8,
     "Population structure and change in urban and rural places; demographic, cultural and ethnic diversity; migration and its effects; how places are "
     "represented in different media.",
     [(r"population structure|demographic|ethnic|diversity|age structure|migration|census", 5)]),
    ("4B.2", "div-perceptions", "Perceptions and lived experience of diverse places", 8,
     "How people's perceptions and attachment to place vary (age, gender, ethnicity, sexuality, religion); representation of places (formal and informal "
     "sources); segregation and community cohesion.",
     [(r"perception|representation|attachment|segregation|cohesion|lived experience|identity", 6)]),
    ("4B.3", "div-tensions", "Tensions and managing diverse places", 8,
     "Tensions from demographic and cultural change; conflict over development and resources; strategies to manage change and their success for "
     "different groups.",
     [(r"tension|conflict|exclusion|inequalit|integration|management|community", 4)]),
    ("7.1", "super-power", "Superpowers and patterns of power", 9,
     "What superpowers are: hard and soft power, economic, military, cultural and political characteristics; uni-, bi- and multipolar worlds; emerging "
     "powers (BRICS, China); theories (modernisation, dependency, world systems).",
     [(r"superpower|hard power|soft power|unipolar|bipolar|multipolar|emerging power|brics|world systems|dependency|modernisation", 6)]),
    ("7.2", "super-impacts", "Impacts of superpowers", 9,
     "Superpowers and the global economy (TNCs, IGOs: WTO, IMF, NATO, UN); environmental impacts and resource demand; geopolitical influence and "
     "intervention.",
     [(r"igo|nato|united nations|wto|imf|resource demand|influence|intervention|veto", 5)]),
    ("7.3", "super-spheres", "Spheres of influence and contested areas", 9,
     "Spheres of influence and contested regions (the Arctic, South China Sea, Africa); tensions between superpowers; future power and economic "
     "and demographic challenges.",
     [(r"sphere of influence|contested|arctic|south china sea|belt and road|tension|future|demographic challenge", 6)]),
    ("8A.1", "health-development", "Human development and health", 8 + 2,
     "Measures of development (GDP, HDI); health and life expectancy variations; the role of education and access to healthcare; development "
     "goals (MDGs, SDGs).",
     [(r"hdi|gdp|life expectancy|health|education|development|sdg|mdg|infant mortality", 5)]),
    ("8A.2", "health-rights", "Human rights", 10,
     "Human rights (UDHR, ECHR) and variations in their protection; gender equality and the rights of minorities; links between human rights and "
     "development; the role of governments and NGOs.",
     [(r"human rights|udhr|echr|gender|equality|minorit|freedom|democracy", 6)]),
    ("8A.3", "health-intervention", "Interventions and their outcomes", 10,
     "Geopolitical interventions: development aid, military action, sanctions; how interventions are evaluated; the contested success of "
     "interventions (Iraq, Afghanistan, aid in Africa).",
     [(r"intervention|aid|military|sanction|ngo|peace|conflict", 6)]),
    ("8B.1", "mig-globalisation", "Globalisation and migration", 11,
     "Patterns and causes of international migration; the role of economic migrants, refugees and asylum seekers; impacts on source and host "
     "countries (remittances, brain drain).",
     [(r"migra|refugee|asylum|remittance|brain drain|diaspora", 6)]),
    ("8B.2", "mig-nation", "Nation states and identity", 11,
     "The nature and formation of nation states; borders and nationalism; national identity and its challenges (globalisation, devolution, "
     "separatism).",
     [(r"nation state|nationalism|border|identity|devolution|separatis|independence", 6)]),
    ("8B.3", "mig-sovereignty", "Sovereignty, global governance and challenges", 11,
     "Global organisations (UN, IMF, World Bank) and their influence on national sovereignty; threats to sovereignty (conflict, failed states, "
     "migration crises); the role of NGOs and international law.",
     [(r"sovereign|global governance|united nations|failed state|international law|unhcr", 6)]),
    ("P3.1", "synoptic", "Synoptic investigation: players, attitudes and futures", 12,
     "Paper 3 links the compulsory content through three synoptic themes: players (individuals, groups, organisations), attitudes and actions, and "
     "futures and uncertainties; evaluating evidence from a resource booklet and making substantiated judgements.",
     [(r"player|attitude|future|uncertain|evaluate|assess|resource booklet|stakeholder|decision", 3)]),
    ("P3.2", "skills", "Geographical skills and fieldwork", 12,
     "Quantitative skills: measures of central tendency and dispersion (mean, median, standard deviation, interquartile range), Spearman's rank, "
     "chi-squared, Mann-Whitney; interpreting graphs, maps and data; qualitative methods; fieldwork planning and evaluation.",
     [(r"calculate|mean|median|standard deviation|interquartile|spearman|chi-squared|mann-whitney|significan|correlation|graph|data|null hypothesis", 6)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "summary": summary, "kw": kw, "papers": s["papers"],
                   "order": i, "option": s.get("option"), "group": s["group"], "rps": []})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)
