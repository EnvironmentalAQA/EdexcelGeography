"""Essay plans for typical extended questions, one per topic (merged by build.py).

Each plan follows how 9GE0 levels-based mark schemes reward answers: a defined focus, AO1 knowledge
applied to the question (AO2), evidence from named places, and a supported judgement.
"""
from gen.model import Note


def P(topic, title, points):
    return Note(topic, [("Essay plan: " + title, points)])


NOTES = [
    P("glac-threats", "Evaluate the view that climate change is the biggest threat to glaciated landscapes (20)", [
        "Intro: define glaciated and periglacial landscapes and their environmental, cultural and economic value; state your line of argument.",
        "Climate change: glacier retreat (Alps lost over half their ice volume since 1850), permafrost thaw releasing methane and damaging infrastructure in Siberia and Alaska; global and long-term.",
        "Human activity: oil and gas in the Arctic (Trans-Alaska Pipeline, spills), tourism footpath erosion in the Lake District, HEP reservoirs; local but often more immediate.",
        "Interactions: warming opens the Arctic to shipping and drilling, so climate change multiplies the human threat.",
        "Management reduces local threats (Antarctic Treaty, national parks) but cannot stop climate change without global mitigation.",
        "Conclusion: climate change is the biggest threat in scale and permanence, but in specific places (e.g. mining regions) human activity is more immediate.",
    ]),
    P("coast-risk", "Assess the relative importance of physical and human factors in increasing coastal flood risk (12)", [
        "Physical: eustatic sea-level rise, storm surges (low pressure + onshore winds), isostatic subsidence in south-east England, low-lying deltas (Bangladesh).",
        "Human: delta subsidence from groundwater extraction, mangrove removal, building on floodplains, dams reducing sediment supply.",
        "Weigh: in Bangladesh, physical exposure is huge but human factors (poverty, population density) turn risk into disaster.",
        "Judgement with evidence for a named coast.",
    ]),
    P("coast-management", "Evaluate the costs and benefits of hard and soft engineering approaches (20)", [
        "Criteria: cost, effectiveness, environmental impact, sustainability, social equity.",
        "Hard engineering at Mappleton (rock groynes 1991) protected the village but increased erosion south of it; sea walls are expensive and need maintenance.",
        "Soft engineering: beach nourishment at Bournemouth, managed realignment at Medmerry creating habitat and reducing flood risk to 350 homes.",
        "SMPs and cost–benefit analysis decide where to hold the line; communities left undefended (Happisburgh) lose out.",
        "Conclusion: soft and integrated approaches are more sustainable long term, but hard engineering remains necessary where high-value assets are at risk.",
    ]),
    P("water-cycle", "Explain how human activity can change drainage basin flows (8)", [
        "Deforestation: less interception and transpiration; more overland flow; shorter lag time (Amazon).",
        "Urbanisation: impermeable surfaces and drains speed runoff; higher peaks.",
        "Groundwater abstraction lowers water tables and baseflow.",
        "Dams and reservoirs regulate flows and increase evaporation.",
    ]),
    P("water-deficit-surplus", "Evaluate the role of human actions in increasing the risk of flooding (12)", [
        "Land-use change: urbanisation and deforestation increase runoff and peak discharge.",
        "Floodplain building increases exposure.",
        "Physical drivers: intense rainfall, snowmelt, monsoon; climate change intensifying the hydrological cycle.",
        "Judgement: physical events trigger floods but human actions increase both the hazard and vulnerability.",
    ]),
    P("water-insecurity", "Evaluate the success of different approaches to managing water supply (20)", [
        "Hard engineering: mega-dams (Three Gorges), transfers (South–North), desalination (Israel ~70% of domestic water) – large supply gains but high cost, energy and displacement.",
        "Sustainable schemes: drip irrigation, rainwater harvesting in India, recycling (Singapore NEWater).",
        "Cooperation: transboundary agreements (Nile Basin Initiative) vs conflict.",
        "Judgement: success depends on wealth, governance and scale; combined approaches work best.",
    ]),
    P("carbon-cycle", "Explain how the carbon cycle maintains planetary health (8)", [
        "Balance of fluxes keeps atmospheric CO₂ stable, regulating temperature via the natural greenhouse effect.",
        "Ocean and land sinks absorb about half of human emissions.",
        "Soil carbon supports fertile soils and food production.",
        "Ocean pH remains stable when fluxes are balanced; acidification harms marine ecosystems.",
    ]),
    P("energy-security", "Assess the costs and benefits of unconventional fossil fuels (12)", [
        "Benefits: energy security (US shale), jobs, export revenue, cheaper gas.",
        "Costs: higher emissions, water use and contamination, landscape damage in Alberta, earthquakes from fracking (Blackpool 2011), impacts on First Nations.",
        "Players disagree: TNCs and governments vs environmental groups and local communities.",
        "Judgement: short-term security gains versus long-term climate costs.",
    ]),
    P("carbon-futures", "Evaluate whether adaptation or mitigation is the better response to climate change (20)", [
        "Define both. Mitigation: Paris 2015 pledges, carbon taxes, renewables, CCS; tackles causes but depends on global cooperation.",
        "Adaptation: flood defences, drought-resistant crops, water management; quick local benefits but does not reduce warming and is costly for poor countries.",
        "Uncertainty: tipping points make mitigation more urgent.",
        "Judgement: both are needed; mitigation is essential long-term, adaptation is essential now for vulnerable places.",
    ]),
    P("glob-causes", "Assess the importance of political decisions in accelerating globalisation (12)", [
        "Political: free-trade agreements, WTO, China's open door policy and SEZs, privatisation.",
        "Technological: containerisation, internet, aviation.",
        "Links: technology made global production possible; political decisions allowed it.",
        "Judgement on the most important factor.",
    ]),
    P("glob-impacts", "Assess the extent to which globalisation has increased inequality (12)", [
        "Between countries: global poverty fell sharply; emerging economies grew.",
        "Within countries: rising Gini coefficients in China and the USA; deindustrialised regions vs global cities.",
        "Environmental and cultural inequalities.",
        "Judgement: globalisation has narrowed some gaps but widened others.",
    ]),
    P("glob-consequences", "Assess the success of attempts to manage the consequences of globalisation (12)", [
        "Fairtrade and ethical consumption: benefits for producers, limited scale.",
        "Localism and transition towns: community benefits, small impact on global flows.",
        "Protectionism and migration controls: protect some jobs but raise prices and tensions.",
        "CSR by TNCs: improvements after Rana Plaza, but monitoring is weak.",
        "Judgement on overall success.",
    ]),
    P("regen-places", "Explain why places change their characteristics over time (8)", [
        "Endogenous factors: location, infrastructure, land use.",
        "Exogenous flows: people, investment, ideas.",
        "Economic restructuring from manufacturing to services.",
        "Government policy and planning.",
    ]),
    P("regen-need", "Assess the reasons why some places need regeneration (12)", [
        "Economic decline and deindustrialisation; high IMD scores.",
        "Social exclusion, poor health and education.",
        "Environmental decline and dereliction.",
        "Rural needs: service loss, second homes.",
        "Judgement: economic decline is usually the root cause.",
    ]),
    P("regen-management", "Evaluate the success of a regeneration scheme for different groups (20)", [
        "Criteria: economic, social, environmental, demographic.",
        "Evidence for a named scheme (e.g. London Docklands, Olympic Park, Salford Quays).",
        "Winners: incoming professionals, businesses, investors.",
        "Losers: displaced residents, small businesses.",
        "Judgement on overall success.",
    ]),
    P("div-population", "Explain how migration has changed the demographic and cultural characteristics of places (8)", [
        "International migration: ethnic diversity, younger age structure.",
        "Internal migration: counter-urbanisation, studentification, retirement migration.",
        "Cultural changes: religious buildings, food, festivals.",
        "Named examples with data.",
    ]),
    P("div-perceptions", "Assess the factors that influence people's perceptions of places (12)", [
        "Age, gender, ethnicity, income.",
        "Lived experience and length of residence.",
        "Media representation.",
        "Judgement on the most influential factor.",
    ]),
    P("div-tensions", "Evaluate the success of strategies to manage cultural and demographic change (20)", [
        "Strategies: community cohesion schemes, equality laws, housing policy.",
        "Evidence of success and failure in named places.",
        "Different groups' views of success.",
        "Judgement.",
    ]),
    P("super-power", "Assess the importance of soft power in maintaining superpower status (12)", [
        "Soft power: culture, education, media, values (US universities, Hollywood).",
        "Hard power: military reach, economic sanctions.",
        "Smart power combines them.",
        "Judgement: hard power maintains status but soft power sustains legitimacy.",
    ]),
    P("super-impacts", "Assess the influence of superpowers on the global economy (12)", [
        "Control of IGOs and global finance.",
        "TNCs and trade networks.",
        "Emerging powers' growing influence (Belt and Road, AIIB).",
        "Judgement.",
    ]),
    P("super-spheres", "Assess the reasons why some areas are contested (12)", [
        "Resources: Arctic oil and gas, South China Sea fishing and hydrocarbons.",
        "Strategic routes and territory.",
        "Legal disputes (UNCLOS).",
        "Judgement on the main reason.",
    ]),
    P("health-development", "Assess the extent to which economic growth leads to better health (12)", [
        "Wealth funds healthcare and sanitation.",
        "Counter-examples: Cuba, Kerala.",
        "Inequality within growing economies.",
        "Judgement.",
    ]),
    P("health-rights", "Explain why human rights protection varies between countries (8)", [
        "Governance and rule of law.",
        "Culture and religion.",
        "Conflict.",
        "Economic development and the capacity to enforce rights.",
    ]),
    P("health-intervention", "Evaluate the success of geopolitical interventions in improving human rights (20)", [
        "Development aid: successes in health and education.",
        "Military intervention: mixed results (Sierra Leone vs Iraq, Afghanistan).",
        "Sanctions: limited impact on regimes; harm to civilians.",
        "Judgement.",
    ]),
    P("mig-globalisation", "Assess the impacts of international migration on host countries (12)", [
        "Economic: labour, skills, tax revenue.",
        "Social: diversity, pressure on services.",
        "Political: backlash, nationalism.",
        "Judgement.",
    ]),
    P("mig-nation", "Explain why national identity is hard to define in some countries (8)", [
        "Migration and diversity.",
        "Devolution and separatism.",
        "Globalisation of culture.",
        "Colonial borders.",
    ]),
    P("mig-sovereignty", "Evaluate the view that IGOs have reduced the sovereignty of nation states (20)", [
        "EU law and the ECHR.",
        "IMF structural adjustment conditions.",
        "UN peacekeeping and intervention.",
        "Counter: states choose to join and can leave (Brexit).",
        "Judgement.",
    ]),
    P("synoptic", "How to plan the 24-mark question", [
        "Read the view and the whole resource booklet; note players, attitudes and uncertainties for each side.",
        "State your line of argument clearly in the first paragraph.",
        "Support it with resource evidence (cite figures) and your own knowledge from across the course.",
        "Weigh the evidence against the view and say why it is weaker or stronger.",
        "Discuss future uncertainties and sustainability.",
    ]),
    P("skills", "How to answer fieldwork method questions (6–8)", [
        "Describe the sampling strategy and why it was chosen.",
        "Say how data were recorded and processed.",
        "Explain limitations and how they affect reliability.",
        "Suggest improvements linked to each limitation.",
    ]),
]
