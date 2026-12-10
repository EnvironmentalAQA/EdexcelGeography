"""Fuller revision notes for the physical topics (Topics 1, 2A, 2B, 5, 6), aimed at exam answers.

build.py merges these after the short notes in notes_geog.py.  The 'How to word it for the marks'
sections follow what 9GE0 mark schemes and examiners' reports reward: precise terms, located
examples with data, and a judgement in every 'assess' and 'evaluate' answer.
"""
from gen.model import Note

W = "How to word it for the marks"

NOTES = [
    Note("tect-risk", [
        ("Where and why hazards happen", [
            "Most earthquakes and volcanoes are at <b>plate boundaries</b>. <b>Divergent</b> boundaries (Mid-Atlantic Ridge, Iceland) have shallow earthquakes and effusive basaltic eruptions. <b>Convergent</b> boundaries have the most hazardous activity: oceanic–continental and oceanic–oceanic <b>subduction</b> zones give deep earthquakes along the <b>Benioff zone</b>, explosive andesitic volcanoes (Andes, Japan) and tsunamis; continental–continental <b>collision</b> zones (Himalayas) give shallow, powerful earthquakes but little volcanism. <b>Conservative</b> boundaries (San Andreas) give shallow earthquakes, no volcanoes.",
            "<b>Intra-plate</b> activity happens away from boundaries: <b>hotspots</b> over mantle plumes (Hawaii) and reactivated ancient faults (e.g. New Madrid, USA).",
            "Theory of plate tectonics: <b>mantle convection</b> was the older idea; now <b>slab pull</b> (dense subducting plate drags the rest) is seen as the main driver, helped by <b>ridge push</b> (gravitational sliding from elevated ridges). Evidence: <b>sea-floor spreading</b> and <b>palaeomagnetic striping</b>, ages of ocean crust, fit of continents, matching fossils and rocks.",
        ]),
        ("Hazard processes", [
            "Earthquake waves: <b>P waves</b> (primary, compressional, fastest, pass through solids and liquids), <b>S waves</b> (secondary, shear, solids only, more damaging), <b>L/surface waves</b> (slowest, largest ground movement, most damage).",
            "Secondary hazards: <b>liquefaction</b> of saturated sediments (Christchurch 2011), landslides, <b>tsunamis</b> from sea-floor displacement at subduction zones (2004 Indian Ocean, 2011 Tōhoku).",
            "Volcanic hazards: <b>pyroclastic flows</b> (most deadly), lava flows, tephra and ash falls, toxic gases; secondary <b>lahars</b> (Nevado del Ruiz 1985) and jökulhlaups (glacial outburst floods, Iceland).",
            "Tsunami impacts depend on the wave height, the coastline shape and bathymetry, warning time, population density near the coast and the presence of protective ecosystems such as mangroves.",
        ]),
        (W, [
            "Use place-specific evidence: name the boundary type, the plates and an event with a date and a statistic (e.g. 'Tōhoku 2011, Mw 9.0, subduction of the Pacific plate beneath the Okhotsk plate, ~18,000 deaths, mostly from the tsunami').",
            "For 'explain' questions link process → hazard → impact: 'at a subduction zone, friction locks the plates; stress builds up and is released suddenly, causing a megathrust earthquake that displaces the sea floor and generates a tsunami'.",
            "When asked about the <b>distribution</b> of hazards, describe the pattern first (linear belts along boundaries, Pacific Ring of Fire) and then explain it.",
            "Separate physical causes (boundary type, magnitude, depth, secondary hazards) from human factors (population density, building quality) – most questions on risk want both.",
        ]),
    ], keys=[("Subduction", "Denser oceanic plate sinks beneath another plate into the mantle."), ("Slab pull", "Force from the weight of a sinking plate edge pulling the plate along."),
             ("Liquefaction", "Saturated sediment loses strength during shaking and behaves like a liquid."), ("Hotspot", "Area of volcanic activity above a mantle plume, away from plate boundaries.")],
       mistakes=["Writing generic descriptions of plate boundaries without linking them to the hazard asked about.",
                 "Mixing up P and S waves, or saying collision zones have major volcanoes.",
                 "Using case studies without dates, magnitudes or figures."]),

    Note("tect-disasters", [
        ("Hazard, vulnerability and disaster", [
            "A <b>hazard</b> is a natural event that threatens people and property; it becomes a <b>disaster</b> when it causes significant damage and loss (UN/CRED threshold: 10+ deaths, 100+ affected, a state of emergency or a call for international help).",
            "The <b>hazard–risk equation</b>: Risk = (Hazard × Vulnerability) ÷ Capacity to cope. Increasing capacity (resilience) lowers risk.",
            "The <b>Pressure and Release (PAR) model</b>: <b>root causes</b> (poverty, limited access to power and resources, ideology) → <b>dynamic pressures</b> (lack of training, rapid urbanisation, deforestation, corruption) → <b>unsafe conditions</b> (fragile buildings, informal settlements, low income) meet the hazard and cause a disaster.",
            "<b>Hazard profiles</b> compare events by magnitude, frequency, duration, speed of onset, areal extent and spatial predictability. Measurement scales: <b>Moment magnitude (Mw)</b> for energy released, <b>Modified Mercalli</b> for observed effects, <b>VEI</b> for eruption size.",
        ]),
        ("Development and governance", [
            "Contrasting events: <b>Haiti 2010</b> (Mw 7.0, about 220,000+ deaths; poor building regulation, weak government, dense informal housing in Port-au-Prince) vs <b>Chile 2010</b> (Mw 8.8, about 500 deaths; strict building codes, education, emergency services).",
            "<b>Governance</b> affects vulnerability through building codes and their enforcement, land-use planning, corruption, and the speed and quality of emergency response.",
            "Other factors: population density, urbanisation, education, time of day, the geology (soft sediments amplify shaking), and whether secondary hazards occur.",
        ]),
        (W, [
            "Define terms in the first lines of an extended answer: '<b>vulnerability</b> – how likely people are to suffer harm because of social, economic and political factors'.",
            "Use the PAR model or the hazard–risk equation as a <b>framework</b> for 'why do some hazards become disasters' essays, then test it with two contrasting events.",
            "'Assess' needs a judgement: 'although magnitude matters, the contrast between Haiti and Chile suggests that <b>governance and development</b> are more significant in turning a hazard into a disaster'.",
            "Quote social (deaths, injuries, homelessness) and economic (cost as US$ and % of GDP) impacts separately; developed countries often have higher absolute but lower relative economic losses.",
        ]),
    ], keys=[("Vulnerability", "How susceptible people are to loss from a hazard because of social, economic and political factors."), ("Resilience", "Ability to resist, absorb and recover from a hazard."),
             ("Disaster", "A hazard that causes serious disruption, damage and loss beyond the community's ability to cope."), ("Governance", "How well a country is run: its laws, institutions, decision making and accountability.")],
       mistakes=["Writing only about magnitude and ignoring vulnerability and governance.", "Giving no overall judgement in an 'assess' question.",
                 "Confusing the Mercalli scale (effects) with moment magnitude (energy)."]),

    Note("tect-management", [
        ("Trends and prediction", [
            "Since 1960 the number of reported disasters has risen, deaths have generally fallen (with spikes from mega-disasters: 2004 tsunami, 2010 Haiti), and economic losses have risen sharply as more wealth is exposed. Better reporting explains part of the rise in numbers.",
            "Earthquakes cannot be <b>predicted</b> precisely; <b>forecasting</b> uses probability from past events (seismic gap theory). Volcanic eruptions can often be forecast from gas emissions, ground deformation (tiltmeters, GPS) and small earthquakes.",
            "Early warning: Japan's earthquake early warning system gives seconds of warning; Pacific Tsunami Warning Centre gives minutes to hours.",
        ]),
        ("Management frameworks", [
            "<b>Hazard management cycle</b>: mitigation → preparedness → response → recovery, then back to mitigation.",
            "<b>Park model</b>: plots quality of life against time, showing the fall during the event, relief, rehabilitation and reconstruction; a shallow, short dip shows good preparation.",
            "<b>Modifying the event</b>: land-use zoning, aseismic building design (base isolators, cross-bracing, deep foundations), sea walls and tsunami barriers, lava diversion (Heimaey 1973).",
            "<b>Modifying vulnerability</b>: education and drills (Japan's 1 September Disaster Prevention Day), community preparedness, high-tech monitoring, evacuation routes.",
            "<b>Modifying loss</b>: emergency aid, insurance, short- and long-term recovery; players include governments, NGOs (Red Cross), insurers, the UN.",
        ]),
        (W, [
            "Define '<b>effective</b>' management at the start (fewer deaths, faster recovery, cost-effective), then judge approaches against that definition – examiners rewarded this in recent reports.",
            "Answer the actual question: if it asks <b>why effectiveness varies</b>, compare places and hazard types rather than listing methods.",
            "Use the terms <b>mitigation</b> (reducing the impact before the event) and <b>adaptation</b> (adjusting how people live to reduce vulnerability) precisely – mixing them up costs marks.",
            "Bring in cost and suitability: 'aseismic buildings are effective in Japan but too expensive for most of Haiti, where retrofitting schools and community training are more realistic'.",
        ]),
    ], keys=[("Mitigation", "Actions taken before an event to reduce its impact."), ("Park model", "Disaster response curve showing quality of life before, during and after an event."),
             ("Aseismic design", "Building techniques that let structures withstand earthquake shaking."), ("Forecasting", "Giving the probability of an event over a period of time.")],
       mistakes=["Listing management methods without evaluating them.", "Claiming earthquakes can be accurately predicted.", "Confusing mitigation with adaptation."]),

    Note("glac-past-present", [
        ("Climate change causes", [
            "<b>Milankovitch cycles</b>: eccentricity (~100,000 years), axial tilt/obliquity (~41,000 years), precession (~26,000 years) change the amount and distribution of solar radiation, driving glacial and interglacial periods.",
            "<b>Solar output</b> varies (sunspot cycles; the Maunder Minimum is linked to the Little Ice Age, about 1300–1870). <b>Volcanic eruptions</b> put sulphate aerosols into the stratosphere, causing short-term cooling (Tambora 1815, 'year without a summer').",
            "The Pleistocene had repeated glacials; the Last Glacial Maximum was about 21,000 years ago, when ice covered most of Britain north of a line from the Severn to the Thames; the <b>Loch Lomond Stadial</b> (about 12,900–11,700 years ago) was a short cold return.",
        ]),
        ("Periglacial processes and landforms", [
            "Periglacial environments have <b>permafrost</b> (continuous, discontinuous, sporadic), an <b>active layer</b> that thaws in summer, and frequent freeze–thaw.",
            "Processes: <b>frost heave</b> (ice lenses push stones up, forming <b>patterned ground</b>), <b>freeze-thaw weathering</b> (blockfields, scree), <b>nivation</b> under snow patches (nivation hollows), <b>solifluction</b> (saturated active layer flows downslope over frozen ground, forming lobes and terraces), meltwater erosion.",
            "Landforms: <b>ice wedges</b> (contraction cracks filled with ice), <b>pingos</b> (open-system and closed-system ice-cored hills), patterned ground, blockfields, solifluction lobes, thermokarst.",
            "Relict periglacial landforms in the UK: Dartmoor tors and clitter, chalk dry valleys in southern England.",
        ]),
        (W, [
            "Explain how each process produces a landform: 'repeated freezing creates ice lenses that expand and lift larger stones faster than fine material; stones move outwards and downslope, forming sorted circles or stripes'.",
            "When given a photo or map, describe what is shown (AO2) using evidence from the resource before explaining processes (AO1).",
            "Distinguish <b>glacial</b> (ice-covered) and <b>periglacial</b> (cold, near ice, with permafrost) environments clearly.",
        ]),
    ], keys=[("Permafrost", "Ground that stays at or below 0 °C for at least two consecutive years."), ("Active layer", "Top layer of ground above permafrost that thaws in summer."),
             ("Solifluction", "Slow downslope flow of saturated soil over frozen ground."), ("Pingo", "Ice-cored hill formed in periglacial areas.")],
       mistakes=["Calling periglacial areas glaciated.", "Writing all you know about glacial landforms when the resource shows periglacial features.",
                 "Forgetting that relict landscapes are still being modified by current processes."]),

    Note("glac-processes", [
        ("The glacier as a system", [
            "Inputs: snow, avalanches, rock debris. Stores: ice, debris. Outputs: meltwater, calving, sublimation, evaporation.",
            "<b>Mass balance</b> = accumulation – ablation. A positive balance means the glacier advances; a negative balance means it retreats. The <b>equilibrium line</b> separates the accumulation and ablation zones.",
            "<b>Warm-based</b> (temperate) glaciers have meltwater at the base, move by <b>basal sliding</b> and <b>internal deformation</b>, and are fast (up to hundreds of metres a year). <b>Cold-based</b> (polar) glaciers are frozen to the bed, move mainly by internal deformation, very slowly, and cause little erosion.",
            "Factors affecting velocity: gradient, ice thickness, basal temperature, bedrock (deforming sediment beds speed movement), mass balance. <b>Surges</b> are rapid advances.",
        ]),
        ("Erosion and deposition", [
            "<b>Plucking</b>: meltwater freezes onto jointed rock and pulls blocks away. <b>Abrasion</b>: debris in the base scrapes the bedrock, producing striations and rock flour.",
            "Landforms of erosion: <b>corries</b> (rotational movement, back-wall plucking, lip), <b>arêtes</b> and <b>pyramidal peaks</b>, <b>glacial troughs</b> with truncated spurs and <b>hanging valleys</b>, <b>roches moutonnées</b> (abraded stoss, plucked lee), ribbon lakes.",
            "Deposition: <b>till</b> is unsorted and angular. Landforms: lateral, medial, terminal and recessional <b>moraines</b>; <b>drumlins</b> (streamlined, blunt end up-ice); <b>erratics</b>; till plains.",
            "<b>Fluvioglacial</b> deposits are sorted and rounded by meltwater: <b>eskers</b>, <b>kames</b>, kame terraces, <b>outwash plains</b> (sandur), kettle holes.",
        ]),
        (W, [
            "Name the process, the mechanism and the landform: 'plucking at the back wall steepens it while abrasion beneath the rotating ice over-deepens the hollow, leaving a rock lip'.",
            "Relate mass balance to movement: 'a positive balance thickens the glacier, increasing its weight and basal pressure and so its velocity'. Then evaluate against other factors (gradient, glacier type, geology).",
            "Use the resource: identify only the landforms visible in the image (e.g. a drumlin swarm or hummocky moraine), then explain them. Writing about landforms not shown earns nothing.",
        ]),
    ], keys=[("Mass balance", "Difference between accumulation and ablation over a year."), ("Basal sliding", "Movement of a glacier over its bed on a film of meltwater."),
             ("Till", "Unsorted sediment deposited directly by ice."), ("Fluvioglacial", "Deposited by glacial meltwater, so sorted and rounded.")],
       mistakes=["Describing landforms without the processes that formed them.", "Confusing till (unsorted) with fluvioglacial (sorted) deposits.",
                 "Writing about cold-based glaciers as if they erode strongly."]),

    Note("glac-threats", [
        ("Value of glaciated landscapes", [
            "<b>Environmental</b>: unique ecosystems (tundra), water storage and supply, regulation of the global climate (albedo), carbon in permafrost.",
            "<b>Cultural</b>: home to indigenous peoples (Inuit, Sámi), spiritual value, wilderness and scientific value.",
            "<b>Economic</b>: tourism (Lake District, Alps), farming, forestry, mining and oil (Alaska, Russian Arctic), hydro-electric power and water supply.",
        ]),
        ("Threats and management", [
            "<b>Climate change</b>: glacier retreat, permafrost thaw (methane release, damage to buildings and pipelines), changes to river regimes and ecosystems.",
            "<b>Human activity</b>: tourism (footpath erosion), resource extraction (Trans-Alaska Pipeline), HEP schemes, overgrazing.",
            "Management spectrum: <b>preservation</b> (Antarctica under the 1959 <b>Antarctic Treaty</b> and the 1991 Madrid Protocol banning mining) ↔ <b>sustainable development</b> (national parks with zoning) ↔ <b>exploitation</b>.",
            "Players: governments, TNCs, NGOs (WWF, Greenpeace), indigenous groups, scientists, tourists; each has different attitudes.",
        ]),
        (W, [
            "'Evaluate' threats: weigh <b>global</b> threats (climate change) against <b>local</b> ones (tourism, mining), and short-term against long-term – and reach a conclusion.",
            "Discuss players' views and conflicts: 'oil companies value Alaska's North Slope for revenue, while Inuit groups prioritise caribou herds and cultural survival'.",
            "Use the language of management: preservation, conservation, sustainable management, protected status, stakeholder.",
        ]),
    ], keys=[("Fragile environment", "Environment easily damaged and slow to recover."), ("Antarctic Treaty", "1959 agreement setting Antarctica aside for peaceful scientific use.")],
       mistakes=["Ignoring the different players' attitudes.", "Listing threats without assessing which is most serious."]),

    Note("coast-landforms", [
        ("Classifying coasts", [
            "The <b>littoral zone</b> includes the backshore, foreshore, nearshore and offshore zones.",
            "Coasts can be <b>rocky</b> (high energy, cliffs), <b>sandy</b> (beaches, dunes) or <b>estuarine</b> (low energy, mudflats, salt marsh); long-term classification uses sea-level change (emergent, submergent).",
            "<b>Concordant</b> coasts have rock bands parallel to the coastline (Dalmatian, Lulworth Cove), giving coves; <b>discordant</b> coasts have bands at right angles, giving <b>headlands and bays</b> (Swanage).",
            "Cliff profiles depend on <b>geology</b>: <b>lithology</b> (rock type – igneous resistant, sedimentary less so), <b>structure</b> (dip, faults, joints) and the balance of marine and <b>subaerial</b> processes. Seaward-dipping strata give sloping cliffs prone to slides; landward dips give steep cliffs.",
        ]),
        ("Waves, erosion and deposition", [
            "<b>Constructive</b> waves (low, long wavelength, strong swash) build beaches; <b>destructive</b> waves (high, frequent, strong backwash) erode them.",
            "Erosion: <b>hydraulic action</b>, <b>abrasion</b>, <b>attrition</b>, <b>solution</b> (corrosion). Landforms: wave-cut notches and platforms, caves, arches, stacks, stumps, geos, blowholes.",
            "<b>Longshore drift</b> moves sediment along the coast in the direction of the prevailing wind; deposition forms <b>spits</b> (Spurn Head), <b>bars</b>, <b>tombolos</b> (Chesil Beach), cuspate forelands.",
            "Vegetation stabilises: <b>psammosere</b> (sand-dune succession, marram grass) and <b>halosere</b> (salt marsh succession).",
        ]),
        (W, [
            "Answer the specific landform or factor in the question – examiners noted many wrote about concordant and discordant coasts when asked about <b>cliff profiles</b>.",
            "Explain a landform as a sequence: 'hydraulic action and abrasion exploit a joint in the headland to form a cave; it is enlarged into an arch; the roof collapses through weathering and erosion, leaving a stack'.",
            "Bring in rates: 'Holderness boulder clay retreats about 1.5–2 m a year, compared with a few millimetres a year for granite at Land's End'.",
        ]),
    ], keys=[("Lithology", "The physical and chemical characteristics of a rock."), ("Subaerial processes", "Weathering and mass movement acting on the land, not the sea."),
             ("Concordant coast", "Rock bands run parallel to the coastline."), ("Psammosere", "Plant succession on sand dunes.")],
       mistakes=["Being unclear about the term subaerial.", "Ignoring the word 'cliff profile' or 'lithology' in the question.", "Describing landforms without the processes."]),

    Note("coast-risk", [
        ("Processes on the land", [
            "Weathering: mechanical (freeze-thaw, salt crystallisation, wetting and drying), chemical (carbonation, solution), biological.",
            "Mass movement: <b>rockfalls</b>, <b>slides</b> (translational and <b>rotational slumps</b> in clay, e.g. Holderness, Barton-on-Sea), flows, soil creep.",
            "<b>Sediment cells</b>: 11 major cells in England and Wales, each a closed system of sources, transfers and sinks; <b>sediment budgets</b> balance inputs and outputs.",
        ]),
        ("Sea-level change and risk", [
            "<b>Eustatic</b> change is global (ice melting, thermal expansion). <b>Isostatic</b> change is local land movement (post-glacial rebound in Scotland, sinking in south-east England). Tectonic movement also changes relative sea level.",
            "Landforms of <b>emergence</b> (raised beaches, relict cliffs) and <b>submergence</b> (rias, fjords, Dalmatian coasts).",
            "Coastal flooding risk rises with storm surges (1953 North Sea surge, 2013), low-lying land (Bangladesh, the Netherlands), subsidence and climate change.",
            "Rapid erosion (Holderness) is caused by soft boulder clay, strong destructive waves from a long fetch, narrow beaches and human interruption of sediment supply.",
        ]),
        (W, [
            "'Evaluate' the causes of risk: compare a context threat such as climate change with local factors such as isostatic subsidence or geology, then judge which matters most for a named place.",
            "Recognise 'contribution' wording: show how several processes (subaerial, marine, aeolian) supply sediment, not only one.",
            "Choose suitable examples – examiners have noted Mappleton is a poor example of coastal flooding; use the Humber estuary or Bangladesh instead.",
        ]),
    ], keys=[("Eustatic change", "Global change in sea level from changes in ocean volume."), ("Isostatic change", "Local rise or fall of land relative to the sea."),
             ("Sediment cell", "Stretch of coast within which sediment largely circulates."), ("Storm surge", "Rise in sea level caused by low pressure and strong onshore winds.")],
       mistakes=["Mixing up eustatic and isostatic change.", "Choosing an example that does not fit the question."]),

    Note("coast-management", [
        ("Approaches", [
            "<b>Hard engineering</b>: sea walls, revetments, rock armour (rip-rap), groynes, offshore breakwaters. Effective locally but expensive, and can increase erosion down-drift (terminal groyne syndrome).",
            "<b>Soft engineering</b>: beach nourishment and reprofiling, dune stabilisation, cliff drainage and regrading. Works with natural processes; needs maintenance.",
            "<b>Shoreline Management Plans</b>: for each section choose <b>hold the line</b>, <b>advance the line</b>, <b>managed realignment</b> (Medmerry 2013) or <b>no active intervention</b>. Decisions use <b>cost–benefit analysis</b> and environmental impact assessments.",
            "<b>Integrated Coastal Zone Management (ICZM)</b> manages whole sediment cells, involving all stakeholders.",
            "Losers: property owners where no defence is built (Happisburgh); compensation is limited. Developing countries (Bangladesh, Maldives) face climate refugees.",
        ]),
        (W, [
            "Evaluate each strategy using costs, benefits, environmental impact, sustainability and who wins and loses.",
            "Use real costs: 'rock armour costs about £1,000–£3,000 per metre; sea walls £5,000–£10,000 per metre'.",
            "Conclude on <b>sustainability</b>: 'managed realignment is more sustainable because it creates salt marsh that absorbs wave energy and adapts to sea-level rise'.",
        ]),
    ], keys=[("Managed realignment", "Allowing the sea to flood low-value land to create a natural buffer."), ("Cost–benefit analysis", "Comparing the costs of a scheme with the value of what it protects.")],
       mistakes=["Describing defences without evaluating them.", "Ignoring the knock-on effects of hard engineering down-drift."]),

    Note("water-cycle", [
        ("Systems", [
            "Global hydrological cycle is a <b>closed system</b>: stores in oceans (~97%), ice (~2%), groundwater, lakes, soil, atmosphere and biosphere; flows: evaporation, condensation, precipitation, advection.",
            "Drainage basin is an <b>open system</b>: inputs (precipitation – form, intensity, seasonality), flows (interception, infiltration, throughflow, percolation, groundwater flow, overland flow, channel flow), stores (interception, surface, soil, groundwater), outputs (evapotranspiration, channel discharge).",
            "Water balance: P = Q + E ± change in storage. Soil moisture budget graphs show surplus, utilisation, deficit and recharge.",
            "<b>Storm hydrographs</b>: lag time, peak discharge, rising and falling limbs. Flashy hydrographs come from impermeable rock, steep slopes, urbanisation, small circular basins and saturated soils.",
        ]),
        (W, [
            "Explain human influence: 'deforestation reduces interception and evapotranspiration, so more water reaches the ground, infiltration falls and surface runoff increases, shortening lag time'.",
            "Use the terms of the system exactly – interception, infiltration, throughflow, percolation – and link them in a chain.",
            "Read the hydrograph and quote values: peak discharge (cumecs), lag time (hours).",
        ]),
    ], keys=[("Lag time", "Time between peak rainfall and peak discharge."), ("Evapotranspiration", "Combined loss of water from evaporation and transpiration."),
             ("Infiltration", "Movement of water from the surface into the soil.")],
       mistakes=["Treating the global cycle as an open system.", "Describing a hydrograph without explaining what causes its shape."]),

    Note("water-deficit-surplus", [
        ("Drought and flooding", [
            "Drought types: <b>meteorological</b> (low rainfall), <b>agricultural</b> (soil moisture), <b>hydrological</b> (reduced river flow and groundwater), <b>famine</b>.",
            "Causes: atmospheric processes such as <b>El Niño Southern Oscillation</b> (El Niño brings drought to Australia and Indonesia, wetter conditions to Peru), blocking anticyclones; human factors such as over-abstraction and deforestation (Sahel desertification).",
            "Impacts on ecosystems: wetlands dry out; forests become prone to fire; reduced primary productivity.",
            "Flooding: physical causes (intense or prolonged rainfall, snowmelt, monsoon) and human causes (urbanisation, deforestation, channelisation); UK floods 2007, Cumbria 2009/2015, Bangladesh.",
            "Climate change increases the intensity of the cycle: more intense rainfall and longer droughts, changes in snow and glacier stores, greater uncertainty.",
        ]),
        (W, [
            "Explain the mechanism: 'during El Niño, trade winds weaken; warm water moves east; the low pressure and rising air move to the central Pacific, so Indonesia and Australia have descending air and drought'.",
            "Read questions closely: 'flood risk' is not the same as 'surface runoff', and a question on drought is not a question on flooding.",
            "'Evaluate' the role of human factors against physical ones with named examples.",
        ]),
    ], keys=[("El Niño", "Periodic warming of the eastern Pacific that changes global weather patterns."), ("Hydrological drought", "Reduced river flow and groundwater from prolonged low rainfall.")],
       mistakes=["Getting the El Niño pressure changes the wrong way round.", "Answering on river flooding when asked about drought impacts."]),

    Note("water-insecurity", [
        ("Causes and management", [
            "<b>Physical scarcity</b>: demand exceeds supply (arid Middle East). <b>Economic scarcity</b>: water exists but people cannot afford infrastructure (sub-Saharan Africa).",
            "Rising demand from population growth, urbanisation, irrigation and industry; supply reduced by pollution (salinisation, industrial waste) and over-abstraction (aquifers falling in India, the Ogallala aquifer).",
            "Transboundary conflicts: the Nile (Grand Ethiopian Renaissance Dam), Colorado, Tigris–Euphrates, Indus.",
            "Hard engineering: mega-dams, water transfers (China's South–North Water Transfer), desalination. Sustainable approaches: smart irrigation, rainwater harvesting, recycling, <b>Integrated Drainage Basin Management</b>, water conflicts treaties (Helsinki Rules).",
            "Water price varies with provision; access to clean water is a human right (UN 2010).",
        ]),
        (W, [
            "Evaluate schemes with costs, benefits, sustainability and the players who gain and lose: 'the South–North Transfer supplies Beijing but displaced 330,000 people and reduces flows in the Han river'.",
            "Use the terms water stress (under 1,700 m^3 per person per year) and water scarcity (under 1,000 m^3).",
        ]),
    ], keys=[("Water stress", "Annual supply below about 1,700 m^3 per person."), ("Economic water scarcity", "Water is available but people cannot afford to access it.")],
       mistakes=["Treating all water insecurity as physical scarcity.", "Describing schemes without judging their sustainability."]),

    Note("carbon-cycle", [
        ("Stores and fluxes", [
            "Largest store is <b>geological</b> (sedimentary rocks, fossil fuels); then <b>oceans</b> (dissolved CO_2, mostly deep water), <b>terrestrial</b> (soils, vegetation, peat) and the <b>atmosphere</b>.",
            "<b>Slow carbon cycle</b>: geological processes over millions of years – <b>chemical weathering</b> (carbonation), <b>volcanic outgassing</b>, subduction, sedimentation of shells into limestone.",
            "<b>Fast carbon cycle</b>: photosynthesis, respiration, decomposition, combustion.",
            "Ocean pumps: the <b>biological pump</b> (phytoplankton photosynthesise, carbon sinks as dead organisms and faeces), the <b>carbonate pump</b> (shells of CaCO_3), the <b>physical (solubility) pump</b> (cold, dense water absorbs CO_2 and sinks at high latitudes – thermohaline circulation).",
            "The natural <b>greenhouse effect</b> keeps Earth about 33 °C warmer; human emissions enhance it.",
        ]),
        (W, [
            "Read the qualifier: 'geological processes' means outgassing, weathering and sedimentation – not photosynthesis or ocean pumps.",
            "Link stores and fluxes to balance: 'a balanced cycle means fluxes in and out of stores are equal; fossil fuel combustion moves carbon from a long-term store to the atmosphere faster than sinks can absorb it'.",
            "Explain feedback loops with albedo and permafrost (positive feedback), and their effects on ice volume.",
        ]),
    ], keys=[("Carbon flux", "Movement of carbon between stores, usually in gigatonnes per year."), ("Biological pump", "Transfer of carbon to the deep ocean by marine organisms."),
             ("Outgassing", "Release of CO_2 from volcanoes and vents.")],
       mistakes=["Treating biofuels as automatically carbon neutral.", "Writing biological processes when the question asks about geological processes."]),

    Note("energy-security", [
        ("Energy security", [
            "<b>Energy security</b> means reliable, affordable, accessible supplies. Components: availability, accessibility, affordability, acceptability.",
            "Energy mix depends on physical availability, cost, technology, politics and attitudes; compare the UK, France (nuclear), Norway (HEP), China (coal).",
            "Players: <b>TNCs</b> (ExxonMobil, Shell, Gazprom), <b>OPEC</b>, governments, consumers, pressure groups. Energy pathways (pipelines, tankers) can be disrupted (Russia–Ukraine gas disputes, Strait of Hormuz).",
            "Unconventional fossil fuels: <b>tar sands</b> (Alberta), <b>shale gas</b> via fracking (USA), deep-water oil (Gulf of Mexico, Deepwater Horizon 2010), Arctic oil. They raise supply but have high environmental costs.",
            "Alternatives: renewables, nuclear, biofuels, radical technologies such as carbon capture and storage and hydrogen.",
        ]),
        (W, [
            "'Assess how successful' means judge outcomes, not describe energy security levels: 'the USA has become a net exporter of oil since shale, but at the cost of water contamination and methane leaks'.",
            "Discuss biofuels carefully: they can reduce emissions but land-use change and fertiliser use may cancel the savings.",
        ]),
    ], keys=[("Energy security", "Uninterrupted availability of energy at an affordable price."), ("Energy pathway", "Route by which energy moves from producer to consumer.")],
       mistakes=["Explaining why countries differ in energy security when the question asks how successful they have been.", "Assuming renewable energy has no negative impacts."]),

    Note("carbon-futures", [
        ("Implications and uncertainty", [
            "Climate change affects ecosystems (coral bleaching from ocean acidification, shifting biomes), the hydrological cycle (more intense rainfall, drought, glacier loss), and people (food security, health, sea-level rise).",
            "Uncertainty: future emissions depend on population, economic growth and policy; feedbacks (permafrost methane, albedo, forest dieback) and <b>tipping points</b> (Amazon dieback, ice sheet collapse) are hard to model. IPCC scenarios give ranges.",
            "<b>Mitigation</b> reduces emissions: carbon taxes, renewables, energy efficiency, afforestation, carbon capture and storage, international agreements (Kyoto 1997, Paris 2015).",
            "<b>Adaptation</b> adjusts to impacts: flood defences, drought-resistant crops, water conservation, managed retreat.",
        ]),
        (W, [
            "Contrast the two approaches directly: mitigation tackles the cause but needs global cooperation; adaptation deals with impacts locally but does not reduce emissions.",
            "Make a judgement on which is more effective for a named country or group, and why.",
            "Link back to both carbon and water cycles where the question asks for both – examiners noted imbalanced answers.",
        ]),
    ], keys=[("Tipping point", "Threshold beyond which a system changes rapidly and possibly irreversibly."), ("Adaptation", "Changing behaviour or systems to cope with the effects of climate change.")],
       mistakes=["Confusing mitigation with adaptation and evaluating only one.", "Overstating certainty about future warming."]),
]
