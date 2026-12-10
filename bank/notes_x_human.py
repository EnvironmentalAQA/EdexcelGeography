"""Fuller revision notes for the human topics (Topics 3, 4A, 4B, 7), aimed at exam answers (merged by build.py)."""
from gen.model import Note

W = "How to word it for the marks"

NOTES = [
    Note("glob-causes", [
        ("What drives globalisation", [
            "<b>Globalisation</b> is the growing interconnection and interdependence of the world's economies, cultures and populations through flows of goods, capital, people, information and ideas.",
            "<b>Technology</b>: <b>containerisation</b> cut shipping costs and times; jet aircraft; the internet, mobile phones and fibre-optic cables allow instant communication and 'time-space compression'.",
            "<b>Political and economic decisions</b>: free-trade agreements and trading blocs (EU, NAFTA/USMCA, ASEAN), the <b>WTO</b>, <b>IMF</b> and <b>World Bank</b> promoting liberalisation; privatisation and deregulation; <b>Special Economic Zones</b> (Shenzhen, 1980); government incentives for <b>FDI</b>.",
            "<b>TNCs</b> drive global production networks: outsourcing, offshoring, <b>glocalisation</b> (adapting products to local tastes), tax havens and economies of scale.",
            "Measures of globalisation: the <b>KOF Index</b> (economic, social and political dimensions) and the AT Kearney index. Some places are 'switched off' (North Korea, much of Central Africa) by physical isolation, conflict or political choice.",
        ]),
        (W, [
            "Discuss factors separately and link each to a flow: 'mobile banking such as M-Pesa connected rural Kenyans to national and global financial flows'. Examiners noted answers that did not separate ICT and mobile communications.",
            "Use 'accelerated' language: show change over time (e.g. container ship capacity rose from ~1,000 TEU in the 1960s to over 20,000 TEU today).",
            "'Assess the importance' needs a ranking: argue which factor is most important and why the others depend on it.",
        ]),
    ], keys=[("FDI", "Foreign direct investment: investment by a company in another country's businesses or facilities."), ("Time-space compression", "The world appears smaller because transport and communication are faster."),
             ("Glocalisation", "Adapting global products to suit local markets."), ("Trade liberalisation", "Removing barriers to trade such as tariffs and quotas.")],
       mistakes=["Describing globalisation without explaining what causes it.", "Using examples without data or dates."]),

    Note("glob-impacts", [
        ("Winners and losers", [
            "<b>Global shift</b>: manufacturing moved from developed countries to Asia (China, Bangladesh) for lower costs; developed countries experienced <b>deindustrialisation</b> (Detroit, the north of England) while services and the <b>quaternary</b> sector grew.",
            "Deindustrialised regions can enter a <b>spiral of decline</b>: factory closure → unemployment → lower spending → service closures → out-migration of young skilled people → lower tax revenue → declining services.",
            "Emerging economies gain jobs, infrastructure and rising incomes but also have poor working conditions (Rana Plaza collapse 2013), pollution, and widening rural–urban inequality.",
            "Inequality: the <b>Gini coefficient</b> (0 = equal, 1 = completely unequal) has risen within many countries even as global poverty has fallen.",
            "Migration grows: rural–urban migration feeds megacities and slums (Dharavi, Mumbai); international migration brings remittances and labour but also brain drain.",
            "Environmental impacts: pollution, deforestation, carbon emissions embodied in traded goods.",
        ]),
        (W, [
            "Show <b>both sides</b> for named places: 'China's GDP per capita rose from about US$300 in 1980 to over US$12,000 in 2022, but its Gini coefficient rose to about 0.47'.",
            "When explaining why people in developed countries <b>support</b> global shift, refer to cheaper goods, shareholder profits and new service jobs.",
            "Use resource evidence first (AO2), then add your own knowledge (AO1) – answers that ignore the resource lose marks.",
        ]),
    ], keys=[("Global shift", "Movement of manufacturing from developed to emerging and developing economies."), ("Deindustrialisation", "Decline of manufacturing industry in a region."),
             ("Gini coefficient", "Measure of income inequality from 0 (equal) to 1 (unequal).")],
       mistakes=["Writing only about benefits or only about costs.", "Treating 'developing world' as one place – name countries and regions."]),

    Note("glob-consequences", [
        ("Tensions and responses", [
            "Cultural <b>erosion</b> and <b>westernisation</b>/Americanisation of culture; loss of languages and traditions; some groups resist (France's film quotas, Bhutan limiting tourism).",
            "Environmental damage: pollution and resource extraction in developing countries (Niger Delta oil, Indonesian palm oil); <b>carbon footprints</b> of global supply chains.",
            "Political backlash: anti-immigration movements, rise of nationalism, protectionist tariffs (US–China trade war from 2018), Brexit.",
            "Responses: <b>localism</b> (transition towns such as Totnes, local currencies), <b>Fairtrade</b>, ethical consumption, <b>corporate social responsibility</b> (TNC codes of conduct), recycling and reducing waste, trade protection and immigration controls.",
        ]),
        (W, [
            "Link each response to a specific tension and judge how far it works: 'Fairtrade raises incomes for certified producers but covers a small share of world trade'.",
            "For environmental damage, say which damage is most severe and why – examiners rewarded answers that compared types of damage.",
            "Counter-arguments must connect back to globalisation (e.g. Paris 2015 only counts if you explain how global cooperation reduces damage caused by global trade).",
        ]),
    ], keys=[("Localism", "Prioritising local production, decision-making and culture."), ("Corporate social responsibility", "Business policies to act ethically and reduce harm.")],
       mistakes=["Listing responses without evaluation.", "Not linking counter-arguments back to globalisation."]),

    Note("regen-places", [
        ("Understanding place", [
            "Economic sectors: <b>primary</b>, <b>secondary</b>, <b>tertiary</b>, <b>quaternary</b>. Employment structure has shifted from manufacturing to services and the knowledge economy.",
            "Place profiles combine <b>economic</b> (employment, income), <b>social</b> (health, education, crime), <b>demographic</b> (age structure, ethnicity) and <b>cultural</b> (identity, heritage) characteristics.",
            "Places are shaped by <b>endogenous</b> factors (location, topography, land use, infrastructure) and <b>exogenous</b> factors (flows of people, money, investment, ideas).",
            "Economic changes affect inequality: differences in pay, life expectancy, health and education between places (e.g. Tower Hamlets vs Richmond; Cornwall vs Cambridge).",
        ]),
        (W, [
            "Use your two studied places (your local place and a contrasting place) with figures from census or IMD data.",
            "Explain links: 'decline of manufacturing reduced skilled jobs, so median income fell and the proportion of residents with long-term illness rose'.",
            "Interpret resource data carefully, comparing values and naming the places in the figure (AO2).",
        ]),
    ], keys=[("Quaternary sector", "Knowledge-based jobs: research, ICT, consultancy."), ("Endogenous factor", "Internal characteristic of a place, such as location or land use."),
             ("Exogenous factor", "External influence on a place, such as flows of people or investment.")],
       mistakes=["Giving generic descriptions of places without data.", "Ignoring the resource."]),

    Note("regen-need", [
        ("Why regeneration is needed", [
            "Deprivation is measured by the <b>Index of Multiple Deprivation (IMD)</b>, combining income, employment, health, education, crime, housing and living environment.",
            "Lived experience and attachment influence how people see change: long-term residents, newcomers, businesses and councils may disagree.",
            "Rural needs: loss of services, ageing populations, high house prices from second homes; urban needs: derelict land, unemployment, poor housing.",
            "Government policies: infrastructure investment (HS2, Crossrail), planning laws, deregulation (London Docklands Development Corporation 1981), immigration policy, house-building targets.",
            "Measuring success: changes in income, IMD rank, health, employment, environmental quality and perceptions.",
        ]),
        (W, [
            "Focus on the areas in the question: examiners penalised answers that talked generally about deprivation rather than the named places in the resource.",
            "Use stakeholders' views: 'residents who value community ties may oppose redevelopment even if it raises average income'.",
        ]),
    ], keys=[("IMD", "Index of Multiple Deprivation: a ranked measure of deprivation for small areas in England."), ("Regeneration", "Long-term upgrading of a place's economic, social and environmental conditions.")],
       mistakes=["Treating regeneration only as economic.", "Describing deprivation without explaining why it creates a need for regeneration."]),

    Note("regen-management", [
        ("Strategies and evaluation", [
            "Urban: <b>flagship projects</b> (Salford MediaCityUK), sport-led (Olympic Park, Stratford), culture and heritage-led (Liverpool Albert Dock, Hull City of Culture 2017), retail-led (Westfield).",
            "Rural: diversification, tourism, broadband, affordable housing, rebranding (Cornwall's Eden Project).",
            "<b>Rebranding</b> and <b>reimaging</b> try to change perceptions through marketing, events and iconic buildings.",
            "Players: national and local government, developers, businesses, community groups. Conflicts occur over gentrification and displacement.",
            "Success can be judged by economic (jobs, GVA), social (health, education, IMD), environmental (green space, pollution) and demographic indicators – and different groups judge success differently.",
        ]),
        (W, [
            "Evaluate with evidence for different groups: 'the Olympic Park created new housing, but only about a third was affordable, so many original residents could not afford to stay'.",
            "Explain why regeneration often includes environmental improvement: attracting investment, improving health, raising land values.",
            "For perceptions, state explicitly why reimaging may not change them (persistent media image, unemployment remaining, benefits going to newcomers).",
        ]),
    ], keys=[("Gentrification", "Wealthier people move into an area, raising prices and changing its character."), ("Flagship project", "Large high-profile development intended to trigger further investment.")],
       mistakes=["Judging success on economic data only.", "Ignoring who loses from regeneration."]),

    Note("div-population", [
        ("Population and identity", [
            "Population structure differs between urban (younger, more ethnically diverse) and rural (older, less diverse) places; age–sex pyramids show this.",
            "Changes come from natural change and migration: international migration (Commonwealth migration after 1948, EU expansion 2004), internal migration (counter-urbanisation, retirement migration, studentification).",
            "<b>Diversity</b> includes demographic, cultural, ethnic, religious and social differences.",
            "Places are represented formally (census, ONS data) and informally (media, social media, art); these can give different pictures.",
        ]),
        (W, [
            "Use named policies and data: 'the 1948 British Nationality Act allowed Commonwealth citizens to settle, creating ethnically diverse areas such as Brixton and Southall'.",
            "Explain differences with both demographic and economic reasons; evaluate alternative causes such as retirement migration or regeneration.",
        ]),
    ], keys=[("Counter-urbanisation", "Movement of people from urban to rural areas."), ("Studentification", "Concentration of students changing the character of an area.")],
       mistakes=["Describing population data without explaining the causes.", "Treating diversity as only ethnicity."]),

    Note("div-perceptions", [
        ("Perception and representation", [
            "Perceptions vary with <b>age, gender, ethnicity, sexuality, religion, income</b> and past experience; attachment to place grows with time and community ties.",
            "<b>Lived experience</b> shapes how residents see places; outsiders may rely on media images.",
            "Representation: formal (census, crime statistics, IMD) and informal (TV, film, newspapers, social media, art, music). Each has bias and limitations.",
            "Fieldwork: questionnaires, interviews, photographs, environmental quality surveys, social media analysis.",
        ]),
        (W, [
            "Avoid generic statements ('some people might not like it') – explain why a group perceives a place in a certain way, using the word perception.",
            "Evaluate sources: reliability, date, who produced them, purpose.",
            "A good approach is to judge how far perceptions changed after each example you use.",
        ]),
    ], keys=[("Perception", "How a person understands and feels about a place."), ("Lived experience", "Personal experience of living in a place.")],
       mistakes=["Writing generic answers without linking to perception.", "Using informal sources without noting their bias."]),

    Note("div-tensions", [
        ("Tensions and management", [
            "Tensions arise from segregation, competition for housing and jobs, cultural differences, and rapid change; rural tensions involve second homes and incomers.",
            "Development conflicts: gentrification, planning disputes, religious buildings, protests.",
            "Management: community cohesion strategies, affordable housing, anti-discrimination laws (Equality Act 2010), local events and festivals, community leaders.",
            "Success varies for different groups; measures include crime, community surveys, segregation indices.",
        ]),
        (W, [
            "Assess success for named groups, with evidence: 'Leicester's interfaith forums are credited with good relations, but some neighbourhoods remain highly segregated'.",
            "Use specific policies and supporting evidence to reach higher levels.",
        ]),
    ], keys=[("Segregation", "Separation of groups in space."), ("Community cohesion", "Different groups getting on well together.")],
       mistakes=["Ignoring how different groups see success differently."]),

    Note("super-power", [
        ("Power", [
            "<b>Superpowers</b> have global influence through economic, military, political and cultural strength. <b>Hard power</b> uses military and economic force; <b>soft power</b> uses attraction and culture (Nye); <b>smart power</b> combines them.",
            "Characteristics: economic size (GDP), military reach, political influence (UN Security Council seat), culture, demographics, natural resources.",
            "Patterns: <b>unipolar</b> (USA after 1991), <b>bipolar</b> (Cold War USA–USSR), <b>multipolar</b> (emerging today). Historic power: British Empire (direct colonial control). Modern power: indirect (neo-colonialism, debt, trade).",
            "<b>Emerging powers</b>: China, India, Russia, Brazil (BRICS). Theories: <b>modernisation theory</b> (Rostow), <b>dependency theory</b> (Frank), <b>world systems theory</b> (Wallerstein: core, semi-periphery, periphery).",
        ]),
        (W, [
            "Define hard and soft power at the start, then give scaled examples: 'China's Belt and Road Initiative uses economic power; its Confucius Institutes use soft power'.",
            "When the question says 'economic', stick to economic factors – examiners noted answers drifting into military alliances.",
            "Use data critically: judge how far it shows a country is a superpower and what it leaves out.",
        ]),
    ], keys=[("Soft power", "Influence through culture, values and attraction."), ("Hard power", "Influence through military force and economic pressure."),
             ("Multipolar world", "Power shared among several centres.")],
       mistakes=["Long descriptions of what emerging powers are, instead of answering the question.", "Mixing economic power with military alliances."]),

    Note("super-impacts", [
        ("Impacts", [
            "Superpowers shape the global economy through <b>TNCs</b>, control of <b>IGOs</b> (WTO, IMF, World Bank – weighted voting), and the US dollar as the reserve currency.",
            "Military alliances: <b>NATO</b> and the UN Security Council's permanent five (P5) with vetoes.",
            "Environmental impact: superpowers and emerging powers are the largest emitters (China ~30% of CO_2, USA ~14%); their decisions shape climate agreements.",
            "Geopolitical intervention: military (Iraq 2003, Afghanistan 2001), indirect (arms, aid, sanctions), and cultural influence.",
        ]),
        (W, [
            "Weigh the positive and negative impacts of superpowers on named places, and judge who benefits.",
            "Use resource-based reasoning with your own knowledge; reach a final judgement.",
        ]),
    ], keys=[("IGO", "Intergovernmental organisation, such as the UN or WTO."), ("P5", "The five permanent members of the UN Security Council.")],
       mistakes=["Treating IGOs as neutral when superpowers control voting."]),

    Note("super-spheres", [
        ("Contested areas", [
            "<b>Spheres of influence</b>: areas where a superpower has economic, political or military dominance (Russia in Central Asia, China in Africa).",
            "Contested regions: the <b>Arctic</b> (melting ice opens shipping routes and oil and gas reserves; claims by Russia, Canada, Denmark, USA), the <b>South China Sea</b> (China's 'nine-dash line', island building, shipping lanes, fishing, oil), <b>Africa</b> (Chinese investment vs Western aid).",
            "Future power: economic slowdowns, ageing populations (China, Japan), rising costs of maintaining military power, and the role of new powers such as India.",
        ]),
        (W, [
            "Explain why areas are contested: resources, territory, strategic value, and international law (UNCLOS).",
            "Evaluate future scenarios with evidence and acknowledge uncertainty.",
        ]),
    ], keys=[("Sphere of influence", "Area where one power has significant control."), ("UNCLOS", "UN Convention on the Law of the Sea, setting maritime boundaries.")],
       mistakes=["Describing tensions without explaining their causes."]),
]
