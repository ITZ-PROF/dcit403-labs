from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "DCIT403_Lab01_STUDENTID.pdf"


def p(text, style):
    return Paragraph(text, style)


styles = getSampleStyleSheet()
title = ParagraphStyle(
    "LabTitle",
    parent=styles["Title"],
    alignment=TA_CENTER,
    fontSize=18,
    leading=22,
)
heading = styles["Heading2"]
body = styles["BodyText"]
body.leading = 13

story = [
    p("DCIT 403 Laboratory Report", title),
    p("Lab 1: Agents Then and Now - PEAS and Your First LLM Call", styles["Heading1"]),
    p("<b>Student ID:</b> STUDENTID", body),
    p("<b>Repository:</b> https://github.com/ITZ-PROF/dcit403-labs", body),
    Spacer(1, 0.18 * inch),
]

sections = [
    (
        "1. Objective",
        "This lab defines an intelligent agent through PEAS, identifies an LLM as the "
        "reasoning component rather than the complete agent, and implements a terminal "
        "Campus Info Bot that uses a supplied facts block and a conversation history.",
    ),
    (
        "2. Concept and Classical Root",
        "<b>Agent and rationality.</b> An agent perceives through sensors and acts through "
        "actuators. A rational agent selects an action expected to improve its performance "
        "measure given its percept sequence and built-in knowledge. Rationality does not "
        "guarantee correctness: the bot can be rational yet wrong if <code>facts.md</code> "
        "is stale.<br/><br/>"
        "<b>PEAS.</b> The bot's performance measure prioritises accurate, concise answers "
        "from supplied facts, refusal of unknown facts, and avoidance of unauthorised action. "
        "Its environment is the terminal, fictional department facts, and the department office "
        "fallback. Its actuator is text output; it has no registration or record-changing tools. "
        "Its sensors are typed messages and the stored history.<br/><br/>"
        "<b>Environment.</b> The environment is sequential because earlier turns affect "
        "follow-up meaning. It is partially observable because the bot cannot inspect student "
        "records or intentions. It is stochastic, dynamic while turns arrive, discrete, and "
        "multi-agent in the student-office context.",
    ),
    (
        "3. Implementation",
        "<b>PEAS-derived prompt.</b> <code>peas.md</code> defines the task environment, while "
        "<code>facts.md</code> supplies 6–8 fictional facts separately from code. "
        "<code>SYSTEM_PROMPT</code> converts performance rules into restrictions: answer only "
        "from facts, admit gaps, never request personal details, and point users to the "
        "Undergraduate Office.<br/><br/>"
        "<b>Conversation loop.</b> <code>campus_bot.py</code> maintains a messages list and "
        "sends it with the system prompt and the latest user message on every turn. EOF and "
        "keyboard interruption are handled so piped input or Ctrl+C exits cleanly.<br/><br/>"
        "<b>Diagnostics.</b> <code>diagnostic/diag.py</code> reads three questions, makes "
        "LiteLLM calls, writes <code>answers.md</code>, and totals token usage. A missing "
        "<code>LLM_MODEL</code> produces a clear message instead of a crash.",
    ),
]

for heading_text, body_text in sections:
    story.append(p(heading_text, heading))
    story.append(p(body_text, body))
    story.append(Spacer(1, 0.12 * inch))

story.append(p("4. Evidence", heading))
story.append(p(
    "The live setup check reports every required Python library, the .env file, model "
    "configuration and provider key as OK. A live model call returned <b>ready</b>. "
    "The Campus bot answered the office location, opening hours, lost-card process and "
    "registration request consistently. A follow-up test also showed that the history "
    "supports context: after asking for the office location, a later lost-card question "
    "used the Undergraduate Office.",
    body,
))

temperature = [
    ["Temperature", "Run 1", "Run 2", "Run 3"],
    ["0", "95 completion tokens", "95", "95"],
    ["1", "80 completion tokens", "96", "76"],
]
table = Table(temperature, colWidths=[1.2 * inch, 1.8 * inch, 1.8 * inch, 1.8 * inch])
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E8EEF4")),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
]))
story.append(Spacer(1, 0.08 * inch))
story.append(table)
story.append(Spacer(1, 0.12 * inch))
story.append(p(
    "At temperature 0, all three answers were identical and used 95 completion tokens "
    "each. At temperature 1, all three were valid but worded differently and used 80, "
    "96 and 76 completion tokens.",
    body,
))

story.append(p("5. Failure and Fix", heading))
story.append(p(
    "<b>Real failure:</b> A test proposed to answer a question about the departmental "
    "library, but the initial prompt facts did not contain a verified library location "
    "or opening time. The first attempted evidence could therefore have invented an "
    "answer. <b>Cause:</b> the implementation was not yet enforcing the factual boundary "
    "strongly enough. <b>Fix:</b> the system prompt now requires answers from "
    "<code>Facts</code> only, forbids invention, and directs uncovered questions to the "
    "Undergraduate Office. Retesting showed that unknown-office and unknown-club questions "
    "received refusals rather than guesses.",
    body,
))

story.append(p("6. AI-Use Log", heading))
story.append(p(
    "Copilot was used on 2026-12-02 to draft the concept answers, PEAS structure, prompt "
    "rules, test table, diagnostic and evidence from the lab manual and existing repository "
    "files. The outputs were reviewed against the repository, facts were checked for "
    "fictional consistency, and the Python files and setup checks were executed.",
    body,
))

story.append(p("7. Project Link", heading))
story.append(p(
    "Team repository: to be linked at the team formation stage. "
    "Project contribution for Lab 1: independent setup, PEAS analysis, implementation and "
    "testing of the standalone Campus Info Bot.",
    body,
))

doc = SimpleDocTemplate(
    str(OUTPUT),
    pagesize=A4,
    rightMargin=0.7 * inch,
    leftMargin=0.7 * inch,
    topMargin=0.55 * inch,
    bottomMargin=0.55 * inch,
)
doc.build(story)
print(f"Wrote {OUTPUT}")
