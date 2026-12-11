"""Further depth for the human topics: concepts, evidence and the judgements essays need."""
from gen.model import Note

E = "Concepts, evidence and judgements"


def N(t, pts):
    return Note(t, [(E, pts)])


NOTES = [
    N("glob-consequences", [
        "Dimensions of inequality: income (Gini coefficient), access to services, gender and ethnicity. The 'elephant curve' shows the global middle class and the top 1% gained most from globalisation, while lower-middle incomes in developed countries stagnated.",
        "Environmental consequences: carbon emissions embedded in trade (developed countries 'outsource' emissions), e-waste exported to Ghana and Nigeria, overfishing, deforestation for commodities (palm oil, soy).",
        "Tensions: anti-immigration movements, rise of populism, protests against TNCs.",
        "Judgement: the costs of globalisation are unevenly distributed, which fuels responses at national (protectionism) and local (localism) scales.",
    ]),
    N("regen-places", [
        "Functions of places change over time: rural villages from farming to commuter settlements; inner-city areas from industry to services.",
        "Connections: flows of people, money and investment shape places; global cities like London are highly connected.",
        "Measuring change: census data, IMD, employment data, house prices; qualitative data – photographs, interviews, oral histories.",
    ]),
    N("regen-need", [
        "Inequality: life expectancy varies by over 10 years between the most and least deprived areas of the UK.",
        "Lived experience and attachment influence how people view the need for regeneration.",
        "Players disagree about the need: local residents vs developers vs government.",
    ]),
    N("div-population", [
        "Population characteristics: age structure, ethnic composition, gender ratio, socio-economic mix; change through natural increase and migration.",
        "International migration has created diverse urban areas (London over 300 languages spoken); rural areas generally less diverse.",
        "Internal migration: counter-urbanisation and re-urbanisation (studentification, gentrification).",
        "Data sources: census, ONS, school data, local authority reports.",
    ]),
    N("div-perceptions", [
        "Perceptions are shaped by age, gender, ethnicity, sexuality, religion and wealth; places can feel inclusive or exclusive.",
        "Media representations: 'urban decay' versus 'cultural hubs'; rural idyll versus deprived rural areas.",
        "Lived experience: attachment to place, sense of belonging, fear of crime.",
        "Qualitative methods (interviews, photographs, social media) reveal these differences.",
    ]),
    N("div-tensions", [
        "Tensions: competition for housing and jobs, cultural differences, segregation, gentrification and displacement.",
        "Management: community cohesion policies, consultation, affordable housing schemes, planning laws.",
        "Success measured by reduced conflict, improved cohesion and satisfaction.",
    ]),
    N("super-power", [
        "Hard power: military strength (US defence spending over 800 billion USD), economic power (GDP, trade). Soft power: culture, education, diplomacy.",
        "Emerging powers: China (economic growth, Belt and Road), India, Brazil, Russia.",
        "Patterns of power change over time: British Empire, Cold War bipolarity, US hegemony, emerging multipolarity.",
    ]),
    N("super-impacts", [
        "Economic influence: superpowers dominate IGOs (US in the IMF/World Bank) and TNCs.",
        "Environmental impact: superpowers are the largest emitters (China and US); influence global climate agreements.",
        "Cultural influence: Americanisation through media and brands.",
        "Debate: are superpowers responsible for solving global problems?",
    ]),
    N("super-spheres", [
        "Contested areas: Arctic (Russia, Canada, US, Denmark, Norway claims; Northern Sea Route), South China Sea (China's Nine-Dash Line rejected by a 2016 tribunal), Africa (China's investment).",
        "Tensions over resources, trade routes, military presence.",
        "Future: rising tension between US and China; potential conflicts or cooperation.",
    ]),
    N("health-development", [
        "Relationship between economic development and health: richer countries generally have longer life expectancy, but exceptions exist (Cuba, Kerala in India).",
        "Development goals: Millennium Development Goals (2000–2015) and Sustainable Development Goals (2015–2030).",
    ]),
    N("health-rights", [
        "Human rights norms: some countries prioritise civil rights, others economic rights.",
        "Women's rights: education, health, political representation; variations globally.",
        "Indigenous rights and land claims.",
    ]),
    N("health-intervention", [
        "Development aid: success stories (immunisation programmes) and criticisms (dependency, corruption).",
        "Military intervention: humanitarian justification vs national interests; outcomes often mixed (Libya, Afghanistan).",
        "Measuring success: human rights indicators, development indicators.",
    ]),
    N("mig-globalisation", [
        "Types of migration: economic, forced (refugees), environmental.",
        "Patterns: South–North, South–South, rural–urban.",
        "Impacts: remittances, brain drain, cultural diversity, labour shortages filled.",
    ]),
    N("mig-nation", [
        "Nation states formed from colonial borders; nationalism and separatism (Scotland, Catalonia).",
        "Migration challenges ideas of national identity.",
    ]),
    N("mig-sovereignty", [
        "Global governance: UN, WTO, IMF, regional organisations (EU).",
        "Global commons: Antarctica (Antarctic Treaty), oceans (UNCLOS).",
        "Sovereignty challenged by globalisation and international law.",
    ]),
    N("synoptic", [
        "Use the resource booklet: identify players, their attitudes and possible actions.",
        "Consider futures: business as usual vs radical change.",
        "Link to themes across the specification.",
    ]),
    N("skills", [
        "Statistical tests: Spearman's rank (correlation), chi-squared (difference between observed and expected), Mann-Whitney U (difference between two sets).",
        "Mapping: choropleth, flow lines, dot maps; GIS.",
        "NEA: independent investigation; choosing a question, methods, data presentation, analysis, conclusion and evaluation.",
    ]),
]
