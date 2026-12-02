from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "DCIT403_Lab02_STUDENTID.pdf"
styles = getSampleStyleSheet()
body = styles["BodyText"]
body.leading = 13
title = ParagraphStyle(
    "LabTitle", parent=styles["Title"], alignment=TA_CENTER,
    fontSize=18, leading=22,
)

story = [
    Paragraph("DCIT 403 Laboratory Report", title),
    Paragraph("Lab 2: Architectures - A ReAct Agent From Scratch", styles["Heading1"]),
    Paragraph("<b>Student ID:</b> STUDENTID", body),
    Paragraph("<b>Repository:</b> https://github.com/ITZ-PROF/dcit403-labs", body),
    Spacer(1, 0.18 * inch),
    Paragraph("1. Objective", styles["Heading2"]),
    Paragraph(
        "This lab compares model-only answers with a ReAct loop, implements safe "
        "calculator and Wikipedia tools, and tests the Thought, Action, Observation "
        "protocol and its failure paths.",
        body,
    ),
    Paragraph("2. Concept and Classical Root", styles["Heading2"]),
    Paragraph(
        "Reactive agents map a current percept directly to an action. Deliberative "
        "agents keep a model and plan before acting. ReAct is a modern hybrid: a Thought "
        "is deliberation, an Action is the selected tool or finish operation, and an "
        "Observation is a new percept. The conversation and observations form beliefs, "
        "the task is the desire, and the plan expressed in Thoughts is the intention.",
        body,
    ),
    Paragraph("3. Implementation", styles["Heading2"]),
    Paragraph(
        "<code>tools.py</code> implements a calculator through Python's AST rather than "
        "<code>eval</code>, plus a timeout-controlled Wikipedia lookup. "
        "<code>react_agent.py</code> parses the text protocol, executes actions, feeds "
        "observations back to the model, handles unknown or unparseable replies, and "
        "stops at six steps.",
        body,
    ),
    Paragraph("4. Evidence", styles["Heading2"]),
    Paragraph(
        "Six traces demonstrate the budget calculation, multi-tool use, missing Wikipedia "
        "pages, no-tool completion, malformed output, unknown actions, and parser recovery.",
        body,
    ),
]

table = Table(
    [
        ["Failure", "Response", "Result"],
        ["Unsafe calculator", "Unsupported expression", "Rejected"],
        ["Unparseable reply", "Corrective Observation", "Recovered"],
        ["Unknown action", "Tool guidance Observation", "Recovered"],
        ["Step limit", "Polite stopped message", "No loop runaway"],
    ],
    colWidths=[1.55 * inch, 2.7 * inch, 1.25 * inch],
)
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E8EEF4")),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
]))
story += [Spacer(1, 0.08 * inch), table, Spacer(1, 0.12 * inch)]

story += [
    Paragraph("5. Failure and Fix", styles["Heading2"]),
    Paragraph(
        "<b>Failure:</b> The live Groq provider rejected a text protocol call with "
        "<code>tool_use_failed</code> while the model attempted calculator syntax. "
        "<b>Fix:</b> the agent now catches provider and model-call exceptions, adds the "
        "failure as an Observation, and limits retries. The controlled traces separately "
        "verify parser, tool and recovery behavior.",
        body,
    ),
    Paragraph("6. AI-Use Log", styles["Heading2"]),
    Paragraph(
        "Copilot was used to implement and complete the Lab 2 files and test evidence. "
        "The calculator implementation, parser, failure behavior and trace count were "
        "verified by direct and deterministic tests.",
        body,
    ),
    Paragraph("7. Project Link", styles["Heading2"]),
    Paragraph(
        "Team repository: to be added during team formation. Lab 2 is a standalone "
        "implementation and does not yet connect to the team system.",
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
