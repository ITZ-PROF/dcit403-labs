from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "DCIT403_Lab03_STUDENTID.pdf"
styles = getSampleStyleSheet()
body = styles["BodyText"]
body.leading = 13
title = ParagraphStyle("LabTitle", parent=styles["Title"], alignment=TA_CENTER, fontSize=18, leading=22)

story = [
    Paragraph("DCIT 403 Laboratory Report", title),
    Paragraph("Lab 3: Percepts and Actions as Tools - Function Calling and MCP", styles["Heading1"]),
    Paragraph("<b>Student ID:</b> STUDENTID", body),
    Paragraph("<b>Repository:</b> https://github.com/ITZ-PROF/dcit403-labs", body),
    Spacer(1, 0.18 * inch),
    Paragraph("1. Objective", styles["Heading2"]),
    Paragraph(
        "This lab distinguishes model percepts and actuators, compares native function "
        "calling with text parsing, and exposes pharmacy read/write operations through MCP.",
        body,
    ),
    Paragraph("2. Concept and Classical Root", styles["Heading2"]),
    Paragraph(
        "A read tool or MCP resource gives the agent a percept, while a write tool changes "
        "the environment and acts as an actuator. Native function calling gives the model "
        "JSON tool schemas and structured tool calls, unlike Lab 2's parsed text protocol. "
        "MCP separates the host, client and server and lets the client discover capabilities "
        "at run time.",
        body,
    ),
    Paragraph("3. Implementation", styles["Heading2"]),
    Paragraph(
        "<code>server.py</code> implements three read tools, a price tool and "
        "<code>record_sale</code>. <code>record_sale</code> validates positive quantities "
        "and available stock before changing the CSV. <code>client_agent.py</code> discovers "
        "tool schemas through stdio, sends structured calls to LiteLLM, executes them through "
        "the MCP session and returns results as tool messages.",
        body,
    ),
    Paragraph("4. Evidence", styles["Heading2"]),
]

table = Table(
    [
        ["Check", "Observed result"],
        ["Tool discovery", "5 tools discovered"],
        ["Stock lookup", "Amoxicillin 500mg: 40 packs"],
        ["Price lookup", "2 paracetamol packs: GHS 16"],
        ["Sale", "40 packs changed to 39"],
        ["Oversale", "Refused with available quantity"],
        ["Tool log", "Every call recorded with duration"],
    ],
    colWidths=[1.7 * inch, 4.4 * inch],
)
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E8EEF4")),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
]))
story += [table, Spacer(1, 0.12 * inch)]

story += [
    Paragraph("5. Failure and Fix", styles["Heading2"]),
    Paragraph(
        "<b>Failure:</b> The Groq provider once generated an empty argument object for "
        "<code>search_items</code>, even though the schema requires <code>query</code>. "
        "<b>Fix:</b> the client validates and catches provider/tool-call errors. For "
        "<code>search_items</code>, it supplies the user question as a query only when "
        "the required argument is missing, and provider exceptions return a clear error "
        "instead of crashing.",
        body,
    ),
    Paragraph("6. AI-Use Log", styles["Heading2"]),
    Paragraph(
        "Copilot was used to complete Lab 3 source, concept answers and evidence. Outputs "
        "were checked through direct tool tests and live MCP client calls.",
        body,
    ),
    Paragraph("7. Project Link", styles["Heading2"]),
    Paragraph(
        "Team repository: to be linked during team work. Lab 3 demonstrates the MCP "
        "tool boundary that can later be reused by a team agent.",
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
