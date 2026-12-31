"""In-depth notes for the water/carbon and human topics."""
from bank.notes_y_physical import D

NOTES = [
    D("water-cycle", [
        "Global hydrological cycle is a closed system: oceans hold about 97% of water; the cryosphere about 2%; groundwater most of the remaining fresh water; the atmosphere a tiny fraction but with fast turnover (residence time about 9 days).",
        "The drainage basin is an open system: inputs (precipitation – form, intensity, duration), flows (interception, infiltration, throughflow, percolation, groundwater flow, overland flow), stores (interception, surface, soil, groundwater) and outputs (evapotranspiration, channel flow).",
        "Water budget: P = Q + E ± ΔS. Soil water budget graphs show surplus, utilisation, deficit and recharge through the year.",
        "Storm hydrograph: lag time, peak discharge, rising and falling limbs. Flashy hydrographs: steep slopes, impermeable rock, urban surfaces, high drainage density, saturated soils, deforestation.",
        "Human impacts: deforestation reduces interception and increases runoff (Amazon), urbanisation increases impermeable surfaces, groundwater abstraction lowers water tables.",
    ], [
        "Amazon basin: deforestation reduces evapotranspiration and regional rainfall, risking a tipping point towards savanna.",
    ], ("Assess the extent to which human activity has disrupted the drainage basin cycle (20)", [
        "Land-use change: deforestation and urbanisation alter interception, infiltration and runoff.",
        "Water abstraction and reservoirs alter stores and flows (Aral Sea).",
        "Physical factors (climate variability, El Niño) still dominate at the global scale.",
        "Conclusion: human disruption is greatest at the local/basin scale, smaller at the global scale.",
    ])),
    D("water-deficit-surplus", [
        "Deficit: drought types – meteorological (rainfall shortage), agricultural (soil moisture), hydrological (river and groundwater levels), socio-economic (supply cannot meet demand). Causes: atmospheric processes such as blocking anticyclones and ENSO.",
        "ENSO: El Niño weakens trade winds, warm water shifts east – drought in Australia and Indonesia, floods in Peru. La Niña is the reverse.",
        "Impacts on ecosystems: wetlands dry out; forests more vulnerable to fire.",
        "Surplus: flooding from intense or prolonged rainfall, snowmelt, storm surges; human factors – urbanisation, land drainage, deforestation, channel modification.",
        "Climate change: increased atmospheric moisture (about 7% per °C of warming) intensifies heavy rainfall, while higher evaporation worsens droughts – more extreme hydrological events.",
    ], [
        "Millennium Drought, Australia (about 1997–2009): wheat yields fell, Murray–Darling flows collapsed, desalination plants built.",
        "Storm Desmond 2015: record 24-hour rainfall in Cumbria; Carlisle flooded despite defences.",
    ], None),
    D("water-insecurity", [
        "Physical water scarcity (arid climate, over-abstraction) versus economic water scarcity (lack of investment – much of sub-Saharan Africa). Water stress below 1,700 cubic metres per person per year; scarcity below 1,000.",
        "Causes of rising demand: population growth, urbanisation, rising living standards (diets with more meat), irrigation (about 70% of global use), industry.",
        "Pollution: agricultural runoff, untreated sewage, industrial waste reduce usable supply.",
        "Water pricing and governance: privatisation (Cochabamba, Bolivia 2000 protests) versus water as a human right (UN 2010).",
        "Conflict risk: transboundary rivers (Nile, Indus, Tigris–Euphrates, Mekong); the Helsinki Rules and UN Watercourses Convention aim to share resources fairly.",
    ], [
        "Grand Ethiopian Renaissance Dam: tension with Egypt, which depends on the Nile for most of its water.",
        "Singapore's 'Four National Taps': imported water, local catchment, NEWater (recycled), desalination – an example of a diversified, sustainable approach.",
    ], ("Evaluate the view that hard engineering is the best way to address water insecurity (20)", [
        "Hard engineering (dams, transfers, desalination) increases supply at scale – China's South-North Water Transfer.",
        "But costly, energy-intensive, displaces people, environmental damage, can cause conflict.",
        "Sustainable approaches (smart irrigation, recycling, rainwater harvesting, pricing) are cheaper and long-term but slower and need behavioural change.",
        "Integrated drainage basin management and transboundary treaties address governance.",
        "Conclusion: a combination matched to the level of development and type of scarcity is most effective.",
    ])),
    D("carbon-cycle", [
        "Stores: lithosphere (sedimentary rocks – by far the largest), oceans (deep ocean dissolved carbon), soils, biosphere, atmosphere. Fluxes measured in petagrams (billions of tonnes) per year.",
        "Slow carbon cycle: weathering, sedimentation, subduction and volcanic outgassing over millions of years. Fast carbon cycle: photosynthesis, respiration, decomposition, combustion over days to centuries.",
        "Ocean pumps: biological (phytoplankton fix carbon, which sinks as marine snow), carbonate (shells form calcium carbonate), physical (thermohaline circulation carries carbon-rich cold water down).",
        "Terrestrial sequestration: forests and peatlands; soils store more carbon than vegetation and atmosphere combined.",
        "Human disruption: fossil fuel combustion and deforestation have raised atmospheric CO₂ from about 280 ppm before industrialisation to over 420 ppm; ocean acidification threatens coral reefs.",
    ], [], ("Evaluate the view that the carbon cycle can no longer maintain a balance (20)", [
        "Natural balance: fast and slow cycles balance over long timescales.",
        "Human disruption: emissions exceed natural sinks, raising atmospheric concentrations.",
        "Feedbacks: melting permafrost, forest dieback, reduced ocean uptake.",
        "Conclusion: the cycle is out of balance on human timescales, with potential tipping points.",
    ])),
    D("energy-security", [
        "Energy security: reliable, affordable access to energy. Measured by availability, accessibility, affordability and acceptability.",
        "Energy mix depends on physical availability, cost, technology, politics (e.g. Germany's nuclear phase-out), and public perception.",
        "Players: national governments, TNCs (Shell, ExxonMobil), OPEC, consumers. Energy pathways (pipelines, shipping routes) are vulnerable to disruption – Russia's invasion of Ukraine (2022) exposed Europe's dependence on Russian gas.",
        "Unconventional fossil fuels: tar sands (Alberta – high emissions, habitat loss), shale gas (fracking – groundwater contamination concerns, small earthquakes), deep-water oil (Deepwater Horizon spill 2010).",
        "Alternatives: renewables (falling costs, intermittency), nuclear (low carbon but waste and cost), biofuels (compete with food), radical technologies (carbon capture and storage, hydrogen).",
    ], [], ("Assess the extent to which unconventional fossil fuels can solve energy insecurity (20)", [
        "Increase domestic supply and reduce imports (US shale).",
        "But high environmental costs and lock-in of carbon emissions.",
        "Renewables offer long-term security without emissions.",
        "Conclusion: unconventional fuels are a short-term bridge at best.",
    ])),
    D("carbon-futures", [
        "IPCC projections: warming depends on emissions pathways; uncertainty from feedbacks and human choices.",
        "Mitigation: carbon taxation, renewable energy, energy efficiency, carbon capture and storage, afforestation; global agreements (Kyoto 1997, Paris 2015 – nationally determined contributions).",
        "Adaptation: water conservation, drought-resistant crops, flood defences, managed retreat, solar radiation management (controversial).",
        "Players: governments, TNCs, NGOs, individuals; attitudes range from business-as-usual to radical change.",
    ], [], ("Evaluate the view that adaptation is more effective than mitigation (20)", [
        "Adaptation addresses immediate impacts and local needs.",
        "Mitigation tackles root causes and long-term risks.",
        "Conclusion: both are necessary; mitigation is essential to limit adaptation costs.",
    ])),
    D("glob-causes", [
        "Flows: capital, labour, products, services, information. Factors: improvements in transport (containerisation lowered shipping costs) and ICT (internet, mobile phones), financial deregulation, trade agreements (WTO, EU, USMCA), special economic zones, privatisation.",
        "IGOs (IMF, World Bank, WTO) promoted free trade policies. TNCs spread through outsourcing and offshoring.",
        "KOF globalisation index and the AT Kearney index measure economic, social and political globalisation.",
    ], [
        "China opened special economic zones (Shenzhen, 1980) – attracted FDI and transformed the economy.",
    ], None),
    D("glob-impacts", [
        "Winners: emerging economies (China, India), TNC shareholders, consumers through cheaper goods. Losers: deindustrialised regions in developed countries (US Rust Belt), workers in poorly regulated factories.",
        "Global shift of manufacturing to Asia; services outsourced to India.",
        "Rural–urban migration and urbanisation; international migration flows.",
        "Cultural globalisation: westernisation, loss of local cultures, glocalisation by TNCs.",
    ], [
        "Rana Plaza collapse (Bangladesh 2013): over 1,100 deaths in a garment factory supplying western brands.",
    ], ("Assess the extent to which globalisation has created more winners than losers (12)", [
        "Economic growth and poverty reduction in Asia.",
        "Inequality within countries rising; deindustrialisation.",
        "Environmental and cultural costs.",
        "Conclusion: winners are concentrated; losers widespread.",
    ])),
    D("glob-consequences", [
        "Inequality: Gini coefficient; rising inequality within countries even as global inequality fell.",
        "Environmental consequences: pollution, carbon emissions from transport, resource depletion.",
        "Responses: protectionism (tariffs, US–China trade war), resource nationalism, localism (local currencies, transition towns), ethical consumption (Fairtrade, recycling, carbon offsetting).",
    ], [], None),
    D("regen-places", [
        "Places vary in economic characteristics (employment structure, income), social characteristics (health, education, deprivation), demographic characteristics (age, ethnicity).",
        "Places change through endogenous factors (location, topography, infrastructure) and exogenous factors (flows of people, money, ideas).",
        "Place identity: perceptions shaped by media, lived experience, age and background.",
    ], [], None),
    D("regen-need", [
        "Economic restructuring: deindustrialisation (loss of manufacturing jobs in northern UK towns), decline of coal and steel.",
        "Spiral of decline: job loss, out-migration, falling services, rising deprivation (Index of Multiple Deprivation).",
        "Rural areas: lack of services, ageing population, second homes.",
    ], [], None),
    D("regen-management", [
        "Regeneration types: infrastructure-led (transport links), retail-led (shopping centres), tourism-led, culture-led (museums, events).",
        "Players: national government (Levelling Up funds), local councils, private developers, community groups.",
        "Evaluating success: economic (jobs), social (deprivation), environmental (brownfield reuse); conflicting interests.",
    ], [
        "London Docklands Development Corporation (1981–1998): Canary Wharf; increased jobs but local residents often displaced (gentrification).",
        "Stratford and the 2012 Olympic legacy.",
    ], ("Evaluate the success of regeneration (20)", [
        "Economic gains: jobs and investment.",
        "Social impacts: gentrification and displacement.",
        "Environmental improvements.",
        "Conclusion: success depends on who benefits.",
    ])),
    D("div-population", [
        "Population structure, ethnicity and identity; international and internal migration.",
    ], [], None),
    D("div-perceptions", [
        "Perceptions and lived experience vary by age, gender, ethnicity and socioeconomic status.",
    ], [], None),
    D("div-tensions", [
        "Tensions over change; management strategies.",
    ], [], None),
    D("super-power", [
        "Superpowers have hard power (military, economic) and soft power (culture, values). Mackinder's Heartland theory; Nye's soft power.",
        "Polarity: unipolar after 1991, emerging multipolar world (BRICS).",
        "Mechanisms: colonialism (direct control) and neo-colonialism (economic and political influence).",
    ], [], None),
    D("super-impacts", [
        "Superpowers shape the global economy (Bretton Woods institutions), international decision-making (UN Security Council), and the environment (resource consumption, emissions).",
    ], [], None),
    D("super-spheres", [
        "Spheres of influence, contested areas: Arctic (resource claims, shipping routes), South China Sea (China's artificial islands, UNCLOS disputes).",
    ], [], None),
    D("health-development", [
        "Measures: GDP per capita, HDI, life expectancy, literacy; alternatives like the Happy Planet Index. Development pathways: free-market (Washington Consensus) vs government-led.",
    ], [], None),
    D("health-rights", [
        "Human rights: UDHR (1948), ECHR; variations in protection between countries; women's rights and indigenous rights.",
    ], [], None),
    D("health-intervention", [
        "Interventions: development aid (top-down vs bottom-up), military interventions (Iraq, Afghanistan), and their outcomes for human rights and development.",
    ], [], None),
    D("mig-globalisation", [
        "Migration patterns; causes (economic, conflict, environmental); impacts on source and host countries.",
    ], [], None),
    D("mig-nation", [
        "Nation states, nationalism, identity and borders.",
    ], [], None),
    D("mig-sovereignty", [
        "Global governance and IGOs (UN, IMF, WTO); global commons (Antarctica).",
    ], [], None),
    D("synoptic", [
        "Players, attitudes, actions and futures; using the resource booklet.",
    ], [], None),
    D("skills", [
        "Quantitative skills (statistics, Spearman's rank, chi-squared), qualitative skills (interviews, coding), fieldwork methods.",
    ], [], None),
]
