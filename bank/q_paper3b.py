"""Paper 3 synoptic investigations, set 2 (70 marks each: 4, 8, 8, 8, 18, 24), in the format of SYN-01."""
from gen.model import Q, P, lv

L18 = ["Level 3 (13–18): Detailed, accurate knowledge applied to the resources; balanced assessment with a supported judgement.",
       "Level 2 (7–12): Some knowledge and use of the resources; partial assessment.", "Level 1 (1–6): Limited knowledge; little assessment.",
       "Note: 0 marks – no relevant content."]
L24 = ["Level 4 (19–24): Thorough, well-supported evaluation drawing together evidence from the resources and the wider course; a substantiated conclusion.",
       "Level 3 (13–18): Clear evaluation with some synthesis; judgement mostly supported.", "Level 2 (7–12): Some evaluation; limited synthesis.",
       "Level 1 (1–6): Limited knowledge and evaluation.", "Note: 0 marks – no relevant content."]

QUESTIONS = [
    Q("SYN-03", "synoptic", also=["skills", "coast-risk", "regen-management", "mig-globalisation"], kind="synoptic", title="A sinking coastal megacity", parts=[
        P("Resource A (summary): Coastal City Y, a delta megacity of 11 million people, is sinking by up to 20 cm a year in places because of groundwater "
          "abstraction. Sea level in the region is rising by about 4 mm a year, and 40% of the city lies below high-tide level. Explain two reasons why City Y "
          "is at increasing risk of coastal flooding.", 4,
          ["Reason 1: subsidence from groundwater abstraction lowers the land", "Explanation: more of the city falls below high-tide and storm-surge levels",
           "Reason 2: eustatic sea-level rise from climate change", "Explanation: raises the base level for storm surges and tidal flooding"], d=2),
        P("Resource B gives the annual flooded area of City Y (km²) for eight years: 12, 15, 14, 19, 22, 21, 27, 30. Calculate the mean and the percentage change "
          "between the first and last years, and comment on the trend.", 8,
          lv(8, paper=3) + ["AO3: Mean = 160 / 8 = 20 km²", "AO3: Percentage change = (30 − 12) / 12 × 100 = 150%", "AO3: Clear upward trend with a little year-to-year variation",
                   "AO3: Eight years is a short record; flooded area also depends on individual storms"], d=3),
        P("Explain why rural-urban migrants are often the most vulnerable people in City Y.", 8,
          lv(8, paper=3) + ["AO1: Migrants pulled by jobs, pushed by rural poverty", "AO2: Settle in informal housing on the cheapest, lowest-lying land",
                   "AO2: Little access to piped water so rely on wells (adding to subsidence)", "AO2: Limited insurance, savings or political voice"], d=3),
        P("Suggest how the city government, international donors and local residents might have different views on a giant sea wall.", 8,
          lv(8, paper=3) + ["AO2: Government: protects investment and land value; prestige project", "AO2: Donors: concerned about cost, debt and sustainability",
                   "AO2: Fishing communities: lose access to the sea; may be relocated", "AO2: Wealthy residents and developers gain reclaimed land"], d=3),
        P("Assess the strategies City Y could use to reduce its flood risk.", 18,
          L18 + ["AO1: Hard engineering: sea walls, polders, pumping stations", "AO2: Stop groundwater abstraction by piping water from reservoirs",
                 "AO2: Managed retreat or relocation of the capital function (as Indonesia is doing with Jakarta)", "AO2: Mangrove restoration and land-use zoning; costs and timescales; judgement"], d=4),
        P("Evaluate the view that the future of City Y depends more on global action on climate change than on local decisions.", 24,
          L24 + ["AO1: Causes: local subsidence versus global sea-level rise", "AO2: Subsidence is currently many times faster than sea-level rise, so local action matters most now",
                 "AO2: In the long term sea-level rise depends on global emissions (IPCC scenarios)", "AO2: Players' power, finance and governance; substantiated conclusion"], d=5),
    ]),
    Q("SYN-04", "synoptic", also=["skills", "energy-security", "health-development", "regen-need"], kind="synoptic", title="Closing a coal region", parts=[
        P("Resource A (summary): Region Z produces 60% of its country's coal and 30% of its electricity. The government has pledged to end coal power by 2040. "
          "About 90,000 people work in mining, and life expectancy in the region is three years below the national average. Explain two reasons why closing "
          "the mines would be difficult.", 4,
          ["Reason 1: large share of national electricity", "Explanation: energy security - replacement capacity must be built first",
           "Reason 2: many jobs depend on mining", "Explanation: unemployment and decline of the regional economy / multiplier effect"], d=2),
        P("Resource B shows the share of the country's electricity from coal (%): 2015 48, 2017 45, 2019 41, 2021 38, 2023 31. Calculate the mean annual fall "
          "and estimate when coal would reach 0% at that rate. Comment on the government's 2040 target.", 8,
          lv(8, paper=3) + ["AO3: Fall of 17 percentage points over 8 years = about 2.1 points per year", "AO3: 31 ÷ 2.1 ≈ 15 years after 2023, so about 2038",
                   "AO3: Target is achievable if the trend continues", "AO3: Trends rarely stay linear; the last share is hardest to replace"], d=3),
        P("Explain why health is often worse in former and current coal-mining regions.", 8,
          lv(8, paper=3) + ["AO1: Occupational disease: lung disease, injuries", "AO2: Air pollution from coal burning", "AO2: Deprivation after closures: unemployment, poor diet, smoking",
                   "AO2: Out-migration of young people leaves an older population"], d=3),
        P("Suggest how the mining company, trade unions and environmental groups might view the closure plan differently.", 8,
          lv(8, paper=3) + ["AO2: Company: wants compensation, time to recover investment, or to diversify into renewables", "AO2: Unions: protect jobs, pensions and retraining",
                   "AO2: Environmental groups: want faster closure to cut emissions and pollution", "AO2: Local people may be divided"], d=3),
        P("Assess the strategies that could regenerate Region Z after the mines close.", 18,
          L18 + ["AO1: Just transition funds; retraining", "AO2: Attract renewable energy manufacturing and installation", "AO2: Improve transport links and education",
                 "AO2: Experience of UK coalfields shows slow, uneven recovery; judgement"], d=4),
        P("Evaluate the view that the economic costs of phasing out coal outweigh the environmental benefits.", 24,
          L24 + ["AO1: Costs: jobs, energy prices, stranded assets", "AO2: Benefits: lower carbon emissions, cleaner air, better health",
                 "AO2: Costs fall mainly on one region; benefits are national and global", "AO2: Who decides, timescale and how costs are shared; substantiated conclusion"], d=5),
    ]),
]
