"""Fuller revision notes for Topics 8A and 8B, the Paper 3 synoptic investigation and skills (merged by build.py)."""
from gen.model import Note

W = "How to word it for the marks"

NOTES = [
    Note("health-development", [
        ("Development and health", [
            "Development can be measured economically (<b>GDP per capita</b>, GNI at PPP) or more broadly (<b>HDI</b>: life expectancy, mean and expected years of schooling, GNI per capita). Other measures: Gini coefficient, Gender Inequality Index, Happy Planet Index.",
            "Models of development: Rostow's modernisation model, the Washington Consensus (free markets, privatisation), and alternative views (Bhutan's Gross National Happiness, Cuba's investment in health and education).",
            "Health and life expectancy vary between and within countries because of income, diet, healthcare access, sanitation, education (especially of women), lifestyle and conflict. In the UK, life expectancy differs by about 10 years between richest and poorest areas.",
            "Global goals: the <b>Millennium Development Goals</b> (2000–2015) and the <b>Sustainable Development Goals</b> (2015–2030); progress has been uneven.",
            "Indigenous peoples often have lower life expectancy and health (Aboriginal Australians, Amazonian groups).",
        ]),
        (W, [
            "Show the link: 'female education raises literacy, delays marriage and lowers fertility, improving child health and life expectancy'.",
            "Recognise the limits of measures: 'GDP ignores inequality and the informal economy; HDI is an average and hides regional variation'.",
            "Bring in a counter-example: 'Cuba has a life expectancy similar to the USA despite much lower GDP per capita, suggesting policy matters as much as wealth'.",
        ]),
    ], keys=[("HDI", "Human Development Index combining health, education and income."), ("PPP", "Purchasing power parity: income adjusted for local prices."),
             ("Washington Consensus", "Free-market policies promoted by the IMF and World Bank.")],
       mistakes=["Treating GDP as a complete measure of development.", "Giving national averages without noting variations within countries."]),

    Note("health-rights", [
        ("Human rights", [
            "<b>Universal Declaration of Human Rights</b> (1948): rights to life, liberty, freedom from torture, free expression, education. <b>European Convention on Human Rights</b> (1953) is legally enforceable through the European Court of Human Rights.",
            "Protection varies because of governance, culture, religion, conflict and economic development; some states sign treaties but do not enforce them.",
            "Gender equality: women's rights to education, work, property and political participation vary (Gender Inequality Index); child marriage, gender-based violence.",
            "Rights of minorities and indigenous peoples; links between human rights violations and poor development (e.g. corruption and conflict reduce investment in health).",
            "Measures: Freedom House scores, the Corruption Perceptions Index, rule of law indicators.",
        ]),
        (W, [
            "Explain the <b>reasons</b> rights vary, not just examples of where they vary: 'in states with weak rule of law, courts are not independent, so rights exist in theory but are not enforced'.",
            "Link named rights to development outcomes and give a judgement on importance.",
        ]),
    ], keys=[("UDHR", "Universal Declaration of Human Rights, 1948."), ("Rule of law", "Laws apply equally to all, including governments.")],
       mistakes=["Giving examples of abuses without explaining causes.", "Mentioning rights briefly without linking them to the argument."]),

    Note("health-intervention", [
        ("Interventions", [
            "Forms: <b>development aid</b> (bilateral, multilateral, NGO; tied and untied), <b>military intervention</b> (Iraq 2003, Libya 2011, Sierra Leone 2000), <b>sanctions</b> (Iran, Russia), and trade agreements.",
            "Justifications: humanitarian (Responsibility to Protect), security (war on terror), economic interests.",
            "Evaluation: measured by changes in life expectancy, education, GDP, freedom indices and stability; outcomes are contested. Afghanistan: girls' education improved, then reversed after 2021; Iraq: regime removed but long insurgency and casualties.",
            "Aid debates: aid dependency, corruption, tied aid serving donor interests; successes in vaccination (GAVI, smallpox eradication) and microfinance.",
        ]),
        (W, [
            "Focus on specific human rights the intervention aimed to protect, rather than general 'help'.",
            "Judge success by stating the criteria first, then weighing evidence for and against, with a conclusion.",
        ]),
    ], keys=[("Tied aid", "Aid that must be spent on goods and services from the donor country."), ("Responsibility to Protect", "UN principle that the international community may intervene to stop mass atrocities.")],
       mistakes=["Describing interventions without evaluating them.", "Including aid examples that are not explained as part of the argument."]),

    Note("mig-globalisation", [
        ("Migration", [
            "Types: economic migrants, refugees (fleeing persecution, protected by the 1951 Refugee Convention), asylum seekers, internally displaced people, forced and voluntary, temporary and permanent.",
            "Causes: push and pull factors, intervening obstacles; globalisation increases flows through transport, communication, TNC recruitment and free movement agreements (EU Schengen area).",
            "Impacts on source countries: <b>remittances</b> (about a quarter of Nepal's GDP), brain drain, ageing population left behind. Host countries: labour supply, skills, tax revenue, cultural diversity, pressure on services, tension.",
            "Rates of assimilation vary with language, culture, policy, the size of the community and generation.",
            "Migration policies: points-based systems (UK, Australia), open borders, refugee quotas.",
        ]),
        (W, [
            "Use data: 'remittances to low- and middle-income countries were about US$650 billion in 2022, more than official aid'.",
            "When asked for reasons for different assimilation rates, explain each reason clearly rather than describing migration in general.",
            "Read the resource and stick to its focus (e.g. international, not rural–urban, migration).",
        ]),
    ], keys=[("Remittances", "Money sent home by migrants."), ("Assimilation", "Process by which migrants adopt the culture of the host society.")],
       mistakes=["Discussing rural–urban migration when the question is about international migrants.", "Describing migration without explaining reasons."]),

    Note("mig-nation", [
        ("Nation states", [
            "A <b>nation</b> is a group of people with a shared identity; a <b>state</b> is a territory with a government and sovereignty; a <b>nation state</b> combines them.",
            "Nation states formed through colonialism and independence, conflict and treaties (e.g. borders drawn by colonial powers in Africa, Sykes–Picot in the Middle East).",
            "Borders can be natural or artificial; disputes arise (Kashmir, Crimea).",
            "Nationalism can unite or divide; separatism (Catalonia, Scotland 2014 referendum, Kurdistan) challenges states.",
            "National identity is challenged by globalisation, migration, devolution and multiculturalism; ease of definition varies with size, migration history and shared language.",
        ]),
        (W, [
            "Support headline reasons with examples – examiners noted answers that named reasons (size, language, history) without exemplification.",
            "Explain how colonial borders created present-day tensions, with named places.",
        ]),
    ], keys=[("Nation state", "A state whose people share a common national identity."), ("Separatism", "Movement for a region to become independent from a state.")],
       mistakes=["Listing factors without exemplifying them.", "Confusing nation and state."]),

    Note("mig-sovereignty", [
        ("Global governance", [
            "IGOs: the <b>UN</b> (peacekeeping, Security Council), <b>IMF</b> (loans with conditions, structural adjustment programmes), <b>World Bank</b>, <b>WTO</b>, <b>NATO</b>, <b>EU</b>.",
            "Sovereignty is pooled or reduced when states accept international rules (EU law, European Court of Human Rights) or loan conditions.",
            "Threats to sovereignty: conflict, <b>failed states</b> (Somalia, Syria), terrorism, global financial crises, TNC power, migration crises.",
            "Responses: international cooperation on refugees, climate agreements, peacekeeping; criticism that IGOs are dominated by powerful states.",
        ]),
        (W, [
            "Explain how a named IGO affects sovereignty: 'the European Court of Human Rights can rule that UK law breaches the Convention, which limits parliamentary sovereignty in practice'.",
            "Evaluate whether global governance helps or harms different states; reach a judgement.",
        ]),
    ], keys=[("Sovereignty", "Authority of a state to govern itself without outside interference."), ("Failed state", "State that cannot provide security or basic services.")],
       mistakes=["Describing IGOs without linking to sovereignty."]),

    Note("synoptic", [
        ("Paper 3 approach", [
            "Paper 3 gives a <b>resource booklet</b> on an unseen place or issue linked to compulsory topics (tectonics, coasts or glaciation; globalisation; regeneration or diverse places; water; carbon; superpowers; health or migration).",
            "Three synoptic themes run through every answer: <b>players</b> (individuals, groups, organisations: governments, TNCs, NGOs, IGOs, communities), <b>attitudes and actions</b> (how values shape decisions), and <b>futures and uncertainties</b> (scenarios, risks, sustainability).",
            "Question types: 4-mark questions (explain, calculate, comment on a statistic), 8-mark 'analyse', 18-mark 'evaluate' and a final 24-mark 'evaluate the view' question that draws on the whole booklet.",
        ]),
        (W, [
            "Use the resources constantly: quote figure numbers and data (AO3 rewards interpretation of the resources).",
            "Identify players and their contrasting views – examiners noted few answers explored how views varied across a society.",
            "In the 24-mark question, test the view against criteria (economic, social, environmental, short- and long-term), weigh the evidence on each side and reach a clear judgement. Discuss uncertainties.",
            "Bring in your own knowledge from the compulsory topics to support points, but do not let it replace the resources.",
        ]),
    ], keys=[("Players", "People and organisations who influence or are affected by an issue."), ("Futures and uncertainties", "How an issue may develop and how predictable that is.")],
       mistakes=["Ignoring the resource booklet.", "Sitting on the fence in the 24-mark question.", "Treating a society as one view."]),

    Note("skills", [
        ("Statistics and fieldwork", [
            "Central tendency: <b>mean</b>, <b>median</b>, <b>mode</b>. Dispersion: <b>range</b>, <b>interquartile range</b> (Q3 – Q1), <b>standard deviation</b>. Start any data analysis with central tendency.",
            "<b>Spearman's rank</b>: tests correlation between two variables; r_s = 1 – 6Σd² ÷ (n³ – n); compare with the critical value at 0.05.",
            "<b>Chi-squared</b>: compares observed with expected frequencies. <b>Mann-Whitney U</b> or t-test: compare two samples.",
            "Hypotheses and null hypotheses; significance levels; correlation is not causation.",
            "Sampling: random, systematic, stratified; point, line and area sampling. Primary vs secondary data; qualitative vs quantitative.",
            "Independent Investigation (NEA): 3,000–4,000 words, own question, primary and secondary data, analysis and evaluation.",
        ]),
        (W, [
            "State the result of a test fully: 'r_s = 0.82 is greater than the critical value (0.564 at 0.05, n = 10), so we reject the null hypothesis: there is a significant positive correlation'.",
            "Evaluate methods: sample size, timing, accuracy of equipment, bias in questionnaires, representativeness.",
            "Suggest improvements linked to a specific weakness.",
        ]),
    ], keys=[("Interquartile range", "Spread of the middle 50% of data (Q3 – Q1)."), ("Null hypothesis", "Statement that there is no significant relationship or difference.")],
       mistakes=["Skipping central tendency and jumping to complex statistics.", "Claiming causation from correlation."]),
]
