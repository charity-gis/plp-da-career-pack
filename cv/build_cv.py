"""Builds cv/Charity_Lovi_CV.pdf. Edit the text below, then run:

    pip install reportlab
    python cv/build_cv.py
"""
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (HRFlowable, ListFlowable, ListItem, Paragraph,
                                SimpleDocTemplate, Spacer)

OUT = Path(__file__).with_name("Charity_Lovi_CV.pdf")

# ------------------------------------------------------------------ content
NAME = "Charity Lovi"
CONTACT = ('lovicharity2000@gmail.com · '
           '<link href="https://github.com/charity-gis" color="#1757ac">github.com/charity-gis</link> · '
           '<link href="https://www.linkedin.com/in/YOUR-PROFILE" color="#1757ac">LinkedIn</link> · Kenya')

SUMMARY = (
    "Data analyst and geomatics engineer who turns messy public and business data into clear decisions. "
    "Skilled in Python (pandas, NumPy, SciPy), SQL, statistical testing and data visualisation, with a "
    "strong GIS background (QGIS, ArcGIS Pro, GeoPandas) that adds a spatial lens to analysis. "
    "Completing the PLP Data Analytics programme; capstone ranked Kenya's 47 counties on health-care access "
    "for a public-good capstone. Also experienced in AI automation (n8n, LLM APIs) and ESG analysis."
)

PROJECTS = [
    ("Kenya Health Access, PLP Capstone", "Python · SQL · SciPy · GeoPandas · Looker Studio",
     "https://github.com/charity-gis/plp-capstone-C-charity-lovi", [
        "Built a reproducible Python and SQLite pipeline on 8,932 health facilities and 2019 census data, "
        "ranking all 47 counties and identifying 10 priority counties home to 11.4M people (24% of Kenyans).",
        "Audited data on six quality dimensions and logged 21 cleaning steps, recovering 102 facilities "
        "that a county misspelling would have dropped from the analysis.",
        "Validated findings with 3 statistical tests (Spearman, chi-square, Kruskal-Wallis) and a robustness "
        "check; produced open-source county maps, a 10-slide deck and a filterable Excel stakeholder summary.",
    ]),
    ("PesaPap Growth Analytics (mobile money)", "SQL (CTEs, LAG) · Python · A/B testing",
     "https://github.com/charity-gis/plp-da-a7-pesapap-growth-analytics", [
        "Analysed a simulated 12,000-transaction mobile-money dataset in SQL; flagged 31% of transactions "
        "(KES 5.0M) dated before sign-up and excluded them so growth figures were not inflated.",
        "Evaluated an onboarding A/B test (chi-square, 95% CI): conversion rose from 10.5% to 13.8% "
        "(p = 0.005), about 300 extra customers a year; recommended rollout with a holdout check.",
        "Built RFM segmentation and cohort retention: Champions (18% of customers) drive 37% of value.",
    ]),
    ("Student Performance EDA & Board Report", "pandas · Matplotlib · Looker Studio",
     "https://github.com/charity-gis/plp-da-a4-student-eda-and-board-report", [
        "Ran a five-step EDA on 1,200 learners (simulated data), finding study hours had the strongest link "
        "to scores (r = 0.70) and a 5.6-point public-private gap to guide support budgets.",
        "Designed a one-page board report and Looker Studio dashboard explaining a 19.3% sales slide "
        "driven by two branches (Mombasa -25.5%, Nakuru -26.5%).",
    ]),
    ("Duka Sales & Agent-Network Data Cleanup", "pandas · Excel · data quality",
     "https://github.com/charity-gis/plp-da-a3-duka-sales-and-agent-cleanup", [
        "Wrote a reusable pandas cleaning pipeline: removed 12 duplicates, imputed and flagged 20 missing "
        "amounts and flagged 53 outliers, with a six-dimension quality and Data Protection Act privacy report.",
    ]),
    ("Rainfall Advisory & Market-Stall Analysis", "NumPy · pandas",
     "https://github.com/charity-gis/plp-da-a2-rainfall-advisory", [
        "Analysed monthly rainfall for 5 Kenyan counties with NumPy, imputing missing station readings and "
        "recommending county-specific planting windows for a farmer-support NGO.",
        "Analysed two weeks of market-stall sales, finding 10.7% week-on-week growth and weekend sales "
        "82.5% above weekdays, and flagged 2 products below reorder level.",
    ]),
]

EXPERIENCE = [
    ("GIS/Remote Sensing Intern", "Scarla Africa (start-up), Eldoret, Kenya", "Feb 2026 – Present", [
        "Spearheaded drone, RTK and LiDAR operations, establishing scalable high-precision surveying "
        "workflows from the ground up.",
        "Built core spatial-modelling capabilities, processing remote-sensing data into interactive 3D "
        "digital twins to expand service offerings.",
        "Architected automated geospatial pipelines with low-code tools (n8n) to deliver rapid spatial "
        "intelligence despite start-up operational bottlenecks.",
    ]),
    ("AI Automation Intern", "IntelliVerse, Israel (remote)", "Nov 2025 – Present", [
        "Designed an end-to-end AI automation workflow in n8n, integrating Gemini and GPT APIs for dynamic "
        "content generation and analytics; deployed on Render.",
        "Integrated TikTok and Instagram APIs for automated posting and real-time metrics tracking, and "
        "documented the infrastructure for replication.",
    ]),
    ("Apprentice Land & Engineering Surveyor", "Metes and Bounds Surveys Ltd, Nairobi", "Jan 2025 – May 2025", [
        "Conducted topographical, cadastral and levelling surveys for housing projects, including Marigold II "
        "Townhouses and Southlands & Mathare Affordable Housing.",
    ]),
    ("Apprentice Land Surveyor & GIS Analyst", "Kenya International Boundaries Office, Nairobi",
     "Jan 2024 – May 2024", [
        "Supported the Kenya–Tanzania international boundary reaffirmation (Phase III) and conducted spatial "
        "analysis on the Kenya–South Sudan boundary.",
    ]),
    ("STEM Advocacy Volunteer", "Tech4Dev – Tech Girls Drive", "", [
        "Led outreach promoting STEM education among young girls, coordinating with schools and delivering "
        "engagement sessions.",
    ]),
]

EDUCATION = [
    ("PLP Academy: Data Analytics Specialisation (1 Million Developers cohort)", "2026"),
    ("Jomo Kenyatta University of Agriculture and Technology: BSc Geomatic Engineering and Geospatial "
     "Information Systems. Project: GIS and Remote Sensing in Environmental Impact Assessment", ""),
    ("eMobilis Mobile Technology Institute: Web Development (Python, Django, M-Pesa API)", ""),
]

SKILLS = [
    ("Data analysis", "Python (pandas, NumPy, SciPy, Matplotlib), SQL / SQLite (JOINs, CTEs, window "
                      "functions), Jupyter, Excel, statistical testing, A/B testing, data cleaning & quality audits"),
    ("Visualisation", "Looker Studio, Matplotlib, folium, data storytelling, whiteboard animation"),
    ("Geospatial", "GeoPandas, QGIS, ArcGIS Pro, remote sensing, drone & LiDAR, RTK/GPS, cartography, EIA mapping"),
    ("Other", "Git & GitHub, Django, JavaScript, R, n8n automation, Generative AI / LangChain, Carbon & ESG analysis"),
    ("Languages", "English (fluent), Swahili (fluent), French (basic)"),
]

CERTS = ("Carbon and ESG Analysis, University of Cambridge Online · ArcGIS Imagery, Cartography and Spatial "
         "Data Science MOOCs, Esri · AI Fundamentals, IBM · Digital Earth Africa: Agriculture & Food Security · "
         "Digital Technology & AI for Climate Action, AGNES · Nature, Business & Finance, UNDP · "
         "Aspire Leadership Program")

# ------------------------------------------------------------------ layout
BLUE = HexColor("#1757ac")
GREY = HexColor("#555555")
s_name = ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=20, leading=24, alignment=TA_CENTER, spaceAfter=4)
s_contact = ParagraphStyle("contact", fontName="Helvetica", fontSize=8.8, alignment=TA_CENTER, textColor=GREY)
s_head = ParagraphStyle("head", fontName="Helvetica-Bold", fontSize=10.5, textColor=BLUE, spaceBefore=7, spaceAfter=1)
s_body = ParagraphStyle("body", fontName="Helvetica", fontSize=8.8, leading=11.6)
s_title = ParagraphStyle("title", parent=s_body, fontName="Helvetica-Bold", spaceBefore=4)
s_bullet = ParagraphStyle("bullet", parent=s_body, leading=11.2)


def section(story, title):
    story.append(Paragraph(title.upper(), s_head))
    story.append(HRFlowable(width="100%", thickness=0.6, color=BLUE, spaceAfter=3))


def bullets(items):
    return ListFlowable([ListItem(Paragraph(t, s_bullet), leftIndent=10) for t in items],
                        bulletType="bullet", start="•", leftIndent=10, bulletFontSize=7)


def build():
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm,
                            topMargin=12 * mm, bottomMargin=12 * mm, title="Charity Lovi CV",
                            author="Charity Lovi")
    st = [Paragraph(NAME, s_name), Paragraph(CONTACT, s_contact)]
    section(st, "Professional summary"); st.append(Paragraph(SUMMARY, s_body))

    section(st, "Data Analytics Projects")
    for title, tools, link, items in PROJECTS:
        st.append(Paragraph(f'{title} <font color="#555555" name="Helvetica">| {tools} | '
                            f'<link href="{link}" color="#1757ac">GitHub</link></font>', s_title))
        st.append(bullets(items))

    section(st, "Work experience")
    for role, org, dates, items in EXPERIENCE:
        right = f'<font color="#555555" name="Helvetica"> | {dates}</font>' if dates else ""
        st.append(Paragraph(f"{role}, <font name='Helvetica'>{org}</font>{right}", s_title))
        st.append(bullets(items))

    section(st, "Education")
    for text, year in EDUCATION:
        st.append(Paragraph(text + (f' <font color="#555555">| {year}</font>' if year else ""), s_bullet))
        st.append(Spacer(1, 1.5))

    section(st, "Skills")
    for k, v in SKILLS:
        st.append(Paragraph(f"<b>{k}:</b> {v}", s_bullet))

    section(st, "Certifications"); st.append(Paragraph(CERTS, s_body))
    doc.build(st)
    print("Wrote", OUT.name)


if __name__ == "__main__":
    build()
