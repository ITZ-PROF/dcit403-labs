from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "DCIT403_Lab04_STUDENTID.pdf"
styles = getSampleStyleSheet()
body = styles["BodyText"]
body.leading = 13
title = ParagraphStyle("LabTitle", parent=styles["Title"], alignment=TA_CENTER, fontSize=18, leading=22)

story = [
    Paragraph("DCIT 403 Laboratory Report", title),
    Paragraph("Lab 4: Defined Workflows and Reusable Agent Skills", styles["Heading1"]),
    Paragraph("<b>Student ID:</b> STUDENTID", body),
    Paragraph("<b>Repository:</b> https://github.com/ITZ-PROF/dcit403-labs", body),
    Spacer(1, 0.18 * inch),
    Paragraph("1. Objective", styles["Heading2"]),
    Paragraph(
        "This lab implements a fixed LangGraph complaint workflow and a reusable "
        "<code>SKILL.md</code>, and compares it with a visual n8n export.",
        body,
    ),
    Paragraph("2. Concept and Classical Root", styles["Heading2"]),
    Paragraph(
        "The workflow fixes routing and revision structure while the model fills content "
        "nodes. It demonstrates parallel classification and sentiment analysis, team routing, "
        "draft/check chaining and evaluator-optimizer revision. A skill packages scoped "
        "reusable response knowledge; tools perform operations and MCP shares tools/data.",
        body,
    ),
    Paragraph("3. Implementation", styles["Heading2"]),
    Paragraph(
        "<code>workflow.py</code> builds StateGraph nodes for classification, sentiment, team "
        "routing, drafting, checking and revision. <code>draft</code> loads SKILL.md, policy "
        "and a good example when <code>USE_SKILL=true</code>. The checker requires an apology, "
        "<code>NL-YYYY-NNNN</code> ticket and timeframe. The n8n export contains the chat "
        "trigger, classifier/sentiment nodes, merge and draft chain.",
        body,
    ),
    Paragraph("4. Evidence", styles["Heading2"]),
]

table = Table(
    [
        ["Complaint", "Category", "Verdict", "Required format"],
        ["GHS 350 vs GHS 250", "billing", "PASS", "Apology, ticket, 48h"],
        ["Madina disconnected", "network", "PASS", "Apology, ticket, 24h"],
        ["Move to East Legon", "account", "PASS", "Apology, ticket, 48h"],
    ],
    colWidths=[1.65 * inch, 1.05 * inch, 0.85 * inch, 1.9 * inch],
)
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E8EEF4")),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
]))
story += [table, Spacer(1, 0.12 * inch)]

story += [
    Paragraph("5. Failure and Fix", styles["Heading2"]),
    Paragraph(
        "<b>Failure:</b> The full eight-case before-and-after sweep exhausted provider "
        "quotas and returned HTTP 429/RATE_LIMIT responses. <b>Fix:</b> the workflow has "
        "backup handling, but the provider quota was exhausted. Evidence is reported honestly "
        "rather than replacing failed calls with expectations. The test should be repeated "
        "in batches after quota resets.",
        body,
    ),
    Paragraph("6. AI-Use Log", styles["Heading2"]),
    Paragraph(
        "Copilot was used to review and complete Lab 4 evidence and report support. "
        "Three live complaint runs, JSON validation and Python compilation were executed.",
        body,
    ),
    Paragraph("7. Project Link", styles["Heading2"]),
    Paragraph(
        "The problem statement and team repository milestone belong to the team phase; "
        "the standalone Lab 4 implementation is complete in this repository.",
        body,
    ),
]

doc = SimpleDocTemplate(
    str(OUTPUT), pagesize=A4,
    rightMargin=0.7 * inch, leftMargin=0.7 * inch,
    topMargin=0.55 * inch, bottomMargin=0.55 * inch,
)
doc.build(story)
print(f"Wrote {OUTPUT}")
