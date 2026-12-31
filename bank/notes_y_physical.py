"""In-depth notes for the physical topics: fuller process explanation, case-study detail and a 20-mark essay plan."""
from gen.model import Note


def D(topic, depth, cases=(), plan=None):
    secs = [("In depth", depth)]
    if cases:
        secs.append(("Case-study detail to quote", list(cases)))
    if plan:
        secs.append(("Essay plan: " + plan[0], plan[1]))
    return Note(topic, secs)


NOTES = [
    D("tect-risk", [
        "Plate boundaries: divergent (constructive – basaltic eruptions, shallow earthquakes, e.g. Iceland), convergent (destructive – ocean–continent subduction with explosive andesitic volcanoes and deep earthquakes up to about 700 km in the Benioff zone; continent–continent collision with shallow earthquakes, e.g. Himalayas), conservative (transform – shallow, powerful earthquakes, e.g. San Andreas).",
        "Intra-plate activity: hotspots (Hawaii – a mantle plume) and reactivated ancient faults (New Madrid zone).",
        "Theory: plate movement is driven by mantle convection, ridge push (gravity sliding off elevated ridges) and slab pull (the dominant force – a dense subducting slab drags the plate). Evidence: palaeomagnetism and seafloor spreading.",
        "Risk = hazard × vulnerability ÷ capacity to cope. Exposure is high where population is dense near boundaries (Tokyo, Jakarta) or where people live there for fertile soils, geothermal energy and tourism.",
    ], [
        "Earthquake hazards: ground shaking, liquefaction (Christchurch 2011 – about 400,000 tonnes of silt), landslides, tsunami.",
        "Volcanic hazards: pyroclastic flows, lahars (Nevado del Ruiz 1985 – over 23,000 deaths in Armero), lava, tephra and gas.",
        "Tsunami: Indian Ocean 2004 (about 230,000 deaths across 14 countries; no warning system); Tōhoku 2011 (about 18,000 deaths; Fukushima nuclear accident).",
    ], ("Assess the importance of plate boundary type in determining the level of tectonic risk (12)", [
        "Introduce risk and the hazard–vulnerability relationship; set out the judgement.",
        "Plate boundary type: magnitude and hazard type differ – subduction zones produce the largest earthquakes and the most explosive eruptions and tsunami.",
        "Counter-argument: vulnerability – Haiti 2010 (magnitude 7.0, about 160,000–300,000 deaths) versus Chile 2010 (magnitude 8.8, about 500 deaths): governance, building codes and wealth explain the difference.",
        "Counter-argument: population density and urbanisation increase exposure regardless of boundary type.",
        "Conclusion: boundary type sets the physical hazard, but human factors decide whether it becomes a disaster.",
        "Mark-scheme tip: the top level requires a balanced, evidence-based judgement that runs through the whole essay, using specific data (magnitude, deaths, GDP).",
    ])),
    D("tect-disasters", [
        "Hazard vs disaster: a disaster occurs when a hazard causes significant damage or loss of life (UN – 10 deaths or 100 affected). Pressure and release (PAR) model: root causes → dynamic pressures → unsafe conditions meet the hazard.",
        "Hazard profiles compare magnitude, frequency, duration, speed of onset, areal extent and spatial predictability.",
        "Measurement scales: moment magnitude (Mw), Mercalli (intensity), VEI (volcanic explosivity index).",
        "Development and governance: corruption, poor building regulation and lack of education increase vulnerability; good governance and preparation reduce deaths.",
        "Trends: deaths from tectonic hazards fluctuate with mega-disasters; economic losses rising (more assets exposed); number of reported disasters rising partly due to better reporting.",
    ], [
        "Nepal 2015 (Mw 7.8): about 9,000 deaths; poor building quality, remote mountain communities, landslides blocking access.",
        "Japan 2011 (Mw 9.0): very high economic losses (over 200 billion USD) despite strong preparedness – the tsunami overtopped sea walls.",
        "Turkey–Syria 2023 (Mw 7.8): over 50,000 deaths; poor enforcement of building codes.",
    ], None),
    D("tect-management", [
        "Hazard management cycle: response, recovery, mitigation, preparedness. Park's model: shows the quality of life drop and recovery.",
        "Mitigating the hazard: lava diversion, but earthquakes cannot be prevented. Mitigating vulnerability: hazard-resistant buildings (base isolators, cross-bracing, shock absorbers), land-use zoning, early warning systems (Japan's earthquake early warning), education and drills.",
        "Mitigating loss: emergency aid, insurance, long-term reconstruction.",
    ], [
        "Japan: annual Disaster Prevention Day (1 September), strict building codes, smart meters shut off gas.",
        "Indian Ocean Tsunami Warning System established in 2006 after the 2004 disaster.",
    ], ("Assess the extent to which tectonic hazards can be effectively managed (12)", [
        "Strengths: early warning, building codes and education reduce deaths (Chile, Japan).",
        "Limitations: magnitude can overwhelm defences (Tōhoku); cost limits adoption in poorer countries.",
        "Development and governance determine success.",
        "Conclusion: tectonic hazards can be managed to reduce vulnerability but not the hazard itself.",
    ])),
    D("glac-past-present", [
        "Causes of glaciation: Milankovitch cycles (eccentricity about 100,000 years, obliquity about 41,000 years, precession about 26,000 years), solar variation, volcanic eruptions.",
        "Pleistocene: Last Glacial Maximum about 21,000 years ago; Loch Lomond Stadial about 12,900–11,700 years ago.",
        "Periglacial processes: freeze–thaw, frost heave, ground ice; landforms – pingos, patterned ground, solifluction lobes, ice wedges.",
        "Ice masses: ice sheets, ice caps, valley glaciers, cirque glaciers. Warm-based (melting at the base, faster flow) vs cold-based (frozen to the bed).",
    ], [], None),
    D("glac-processes", [
        "Glacier mass balance: accumulation (snow) and ablation (melting, sublimation, calving). Positive balance – advance; negative – retreat.",
        "Glacier movement: internal deformation, basal sliding (warm-based), regelation creep.",
        "Erosion: abrasion, plucking. Landforms: cirques, arêtes, pyramidal peaks, glacial troughs, hanging valleys, roches moutonnées.",
        "Deposition: till (unsorted, angular) – moraines, drumlins, erratics. Fluvioglacial: sorted, rounded – eskers, kames, outwash plains.",
    ], [], None),
    D("glac-threats", [
        "Values: environmental (biodiversity), cultural, economic (tourism, hydroelectric power, water supply).",
        "Threats: climate change and glacial retreat, resource extraction, tourism pressure.",
        "Management: protected areas (Antarctic Treaty 1959), sustainable tourism, climate change mitigation.",
    ], [
        "Antarctica: the Antarctic Treaty (1959) bans military activity and the Madrid Protocol (1991) bans mining.",
        "Alaska: oil extraction (Trans-Alaska Pipeline) and tourism.",
    ], None),
    D("coast-landforms", [
        "Littoral cell system: sediment inputs, transfers and stores. Rocky, sandy and estuarine coasts; concordant and discordant coastlines.",
        "Geology: lithology and structure control cliff profiles and erosion rates.",
        "Waves: constructive (low, spilling, strong swash) and destructive (high, plunging, strong backwash).",
        "Erosion landforms: wave-cut notches and platforms, caves, arches, stacks, stumps. Deposition: spits, bars, tombolos, salt marshes, sand dunes.",
    ], [
        "Holderness coast: one of the fastest-eroding coasts in Europe (about 2 m per year) because of soft boulder clay.",
    ], None),
    D("coast-risk", [
        "Sea-level change: eustatic (volume of water) and isostatic (land movement). Climate change: thermal expansion and ice melt.",
        "Coastal flooding: storm surges, low-lying areas, subsidence.",
    ], [
        "North Sea storm surge 1953: over 300 deaths in England.",
        "Bangladesh: large delta, cyclones and storm surges.",
    ], None),
    D("coast-management", [
        "Hard engineering: sea walls, groynes, rock armour, revetments. Soft engineering: beach nourishment, dune regeneration, managed realignment.",
        "Shoreline management plans: hold the line, advance the line, managed realignment, no active intervention.",
        "Cost–benefit analysis and environmental impact assessment.",
    ], [
        "Medmerry managed realignment (2013): the largest open-coast realignment in the UK.",
    ], None),
]
