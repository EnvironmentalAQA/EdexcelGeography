"""Practice parts, set 3: the thinnest topics and quantitative skills.  Same format as q_paper1.py."""
from bank.q_paper1 import U, L
from gen.model import Q, P, T

RAIN = T(["Month", "J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"],
         [["Rainfall (mm)", "88", "64", "70", "55", "52", "48", "40", "56", "66", "92", "101", "95"]], caption="Figure 1 Monthly rainfall at a UK weather station")
DEP = T(["Ward", "IMD rank (1 = most deprived)", "Life expectancy (years)"],
        [["A", "1", "74"], ["B", "2", "76"], ["C", "3", "75"], ["D", "4", "79"], ["E", "5", "81"], ["F", "6", "80"]],
        caption="Figure 2 Deprivation and life expectancy in six wards")


def K(id, marks, text, ms, answer="", d=2, title="", figs=None):
    return Q(id, "skills", [P(text, marks, ms, d=d, answer=answer, figs=figs or [])], title=title)


QUESTIONS = [
    # ================================================================ Quantitative skills
    K("SK-01", 1, "Using Figure 1, calculate the range of monthly rainfall.", ["101 − 40 = 61 mm"], answer="61 mm", d=1, title="Range", figs=[RAIN]),
    K("SK-02", 2, "Using Figure 1, calculate the mean monthly rainfall. Show your working.", ["Total 827 mm ÷ 12", "= 68.9 mm (accept 69 mm)"], answer="68.9 mm", d=2, title="Mean", figs=[RAIN]),
    K("SK-03", 3, "Using Figure 1, calculate the interquartile range of monthly rainfall. Show your working.",
      ["Ordered values: 40 48 52 55 56 64 66 70 88 92 95 101", "Lower quartile 53.5 mm; upper quartile 90 mm", "IQR = 36.5 mm"], answer="36.5 mm", d=3, title="Interquartile range", figs=[RAIN]),
    K("SK-04", 3, "Using Figure 2, calculate Spearman's rank correlation coefficient between IMD rank and life expectancy. Show your working.",
      ["Life expectancy ranks (1 = lowest): A1 B3 C2 D4 E6 F5; d² = 0, 1, 1, 0, 1, 1", "Σd² = 4; rs = 1 − (6 × 4) ÷ (6 × 35) = 1 − 24/210",
       "rs = 0.89 (accept 0.886)"], answer="0.89", d=4, title="Spearman's rank", figs=[DEP]),
    K("SK-05", 2, "Using Figure 2 and your answer to the previous question, state what the result shows about deprivation and life expectancy.",
      ["Strong positive correlation between IMD rank and life expectancy", "Less deprived wards have higher life expectancy (a sample of six is small, so check significance tables)"], d=3, title="Interpreting rs", figs=[DEP]),
    K("SK-06", 3, "Explain why a geographer would use a stratified sample rather than a random sample when surveying residents' perceptions of a regeneration scheme.",
      ["Stratified sampling divides the population into groups (age, tenure, ethnicity)", "Samples each group in proportion", "So results represent all groups and avoid bias towards one group"], d=2, title="Sampling"),
    # ================================================================ Thin topics
    U("T-18", "tect-management", 4, "Explain how tsunami warning systems reduce risk.",
      ["Seabed pressure sensors (DART buoys) detect waves", "Data sent by satellite to warning centres", "Warnings broadcast to coastal populations", "Allows evacuation to high ground"], d=2, title="Tsunami warnings"),
    U("T-19", "tect-management", 12, "Assess the role of different players in managing the response to tectonic disasters.",
      L(12, "1 Players: national governments, NGOs (Red Cross), IGOs (UN, World Bank), local communities, insurers", "2 Governments coordinate response and reconstruction (Japan 2011)",
        "2 NGOs and IGOs vital where governance is weak (Haiti 2010) but coordination problems", "2 Local communities are first responders", "2 Judgement"), d=4, title="Players in management"),
    U("T-20", "tect-disasters", 4, "Explain what is meant by a multiple-hazard zone.",
      ["An area exposed to several hazards", "e.g. tectonic, hydrometeorological (typhoons) and landslides", "Hazards may interact (earthquakes trigger landslides)", "Example: the Philippines"], d=2, title="Multiple-hazard zone"),
    U("T-21", "tect-disasters", 12, "Assess the extent to which development level explains differences in the impacts of tectonic events.",
      L(12, "1 Development indicators: GDP, HDI", "2 Higher-income countries have lower deaths but higher economic losses", "2 Governance and preparedness differ within the same development level",
        "2 Physical factors: magnitude, depth, secondary hazards", "2 Judgement"), d=4, title="Development and impacts"),
    U("G-18", "glac-threats", 8, "Explain how climate change threatens the water supply of communities that depend on glaciers.",
      L(8, "1 Glacier retreat reduces long-term meltwater storage", "1 Initial increase in flow ('peak water') then decline", "1 Dry-season flows fall (Andes, Himalaya)",
        "1 Impacts on irrigation, drinking water and HEP", "1 Glacial lake outburst floods"), d=3, title="Meltwater supply"),
    U("G-19", "glac-threats", 6, "Explain why permafrost thaw is a threat to Arctic communities.",
      L(6, "1 Ground subsidence damages buildings and roads", "1 Pipelines and infrastructure fail", "1 Coastal erosion increases", "1 Methane release adds to warming"), d=2, title="Permafrost thaw"),
    U("CL-18", "coast-management", 8, "Explain why managed realignment is becoming more common in the UK.",
      L(8, "1 Rising costs of hard defences", "1 Sea-level rise makes holding the line unsustainable", "1 Creates salt marsh habitat that absorbs wave energy",
        "1 Example: Medmerry (2013)", "1 Compensation for lost habitat (EU Habitats Directive)"), d=3, title="Managed realignment"),
    U("CL-19", "coast-management", 6, "Explain why coastal management can cause conflict between stakeholders.",
      L(6, "1 Residents want their homes protected", "1 Councils limited by budgets and cost-benefit analysis", "1 Conservation groups prefer natural processes", "1 Defences in one place starve sediment downdrift"), d=2, title="Conflict"),
    U("SP-20", "super-impacts", 12, "Assess the extent to which superpowers are responsible for global climate change.",
      L(12, "1 Cumulative emissions of the USA and EU", "2 China now the largest annual emitter", "2 Superpowers lead climate diplomacy (Paris)", "2 Other emitters and per capita measures", "2 Judgement"), d=4, title="Superpowers and climate"),
    U("SP-21", "super-impacts", 4, "Explain how superpowers influence global culture.",
      ["Media and entertainment (Hollywood, streaming services, social media)", "Global brands", "Universities attract students", "Spread of the English language"], d=2, title="Cultural influence"),
    U("D-18", "div-perceptions", 20, "Evaluate the extent to which media representations shape perceptions of urban places.",
      L(20, "1 Media: news, film, social media", "2 Negative stereotypes of inner cities", "2 Lived experience shapes perception more for residents", "2 Age and ethnicity differences",
        "2 Rebranding attempts to change representations", "2 Judgement"), d=5, title="Media and perception"),
    U("R-20", "regen-places", 3, "Explain one reason why house prices vary between places.",
      ["Accessibility to jobs and transport", "Quality of environment / schools", "Demand exceeds supply"], d=1, title="House prices"),
]
