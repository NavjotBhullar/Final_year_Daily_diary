from __future__ import annotations

from pathlib import Path

from .models import DailyEntry, WeeklySummary

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    Image,
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


def load_template(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def render_daily_markdown(template: str, project_name: str, entry: DailyEntry) -> str:
    return template.format(
        date_display=entry.entry_date.strftime("%d %B %Y"),
        project_name=project_name,
        week_number=entry.week_number,
        phase=entry.phase,
        focus=entry.focus,
        tasks_markdown=to_markdown_list(entry.tasks),
        technologies_markdown=to_markdown_list(entry.technologies),
        issue=entry.issue,
        solution=entry.solution,
        learning=entry.learning,
        time_spent_hours=f"{entry.time_spent_hours:.1f}",
    )


def render_weekly_summary_markdown(template: str, project_name: str, summary: WeeklySummary) -> str:
    return template.format(
        week_number=summary.week_number,
        project_name=project_name,
        date_range=f"{summary.start_date:%d %B %Y} to {summary.end_date:%d %B %Y}",
        phase=summary.phase,
        focus=summary.focus,
        overview=summary.overview,
        features_markdown=to_markdown_list(summary.features_completed),
        bugs_markdown=to_markdown_list(summary.bugs_fixed),
        challenges_markdown=to_markdown_list(summary.technical_challenges),
        learnings_markdown=to_markdown_list(summary.learnings),
        technologies_markdown=to_markdown_list(summary.technologies),
        achievements_markdown=to_markdown_list(summary.achievements),
    )


def write_text_file(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def build_weekly_pdf(project_name: str, summary: WeeklySummary, output_path: Path, logo_path: Path | None = None) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title=f"{project_name} - Week {summary.week_number:02d}",
        author="Codex",
    )
    styles = build_styles()
    story = []

    if logo_path and logo_path.exists():
        story.append(Image(str(logo_path), width=36 * mm, height=36 * mm))
        story.append(Spacer(1, 10))

    story.extend(
        [
            Spacer(1, 24),
            Paragraph(project_name, styles["CoverTitle"]),
            Spacer(1, 10),
            Paragraph(f"Weekly Report - Week {summary.week_number:02d}", styles["CoverSubtitle"]),
            Spacer(1, 6),
            Paragraph(f"{summary.start_date:%d %B %Y} to {summary.end_date:%d %B %Y}", styles["CoverMeta"]),
            Spacer(1, 20),
            Paragraph(summary.focus, styles["CoverFocus"]),
            Spacer(1, 26),
            Table(
                [
                    ["Phase", summary.phase],
                    ["Weekly focus", summary.focus],
                    ["Entries covered", str(len(summary.daily_entries))],
                    ["Primary technologies", ", ".join(summary.technologies[:4])],
                ],
                colWidths=[42 * mm, 120 * mm],
                style=TableStyle(
                    [
                        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F4F7FB")),
                        ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                        ("INNERGRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#CBD5E1")),
                        ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#1E3A8A")),
                        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
                        ("FONTSIZE", (0, 0), (-1, -1), 10),
                        ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("PADDING", (0, 0), (-1, -1), 8),
                    ]
                ),
            ),
            PageBreak(),
            Paragraph("Week Overview", styles["SectionTitle"]),
            Spacer(1, 6),
            Paragraph(summary.overview, styles["Body"]),
            Spacer(1, 8),
            bullet_flowable(summary.features_completed, styles["Body"]),
            Spacer(1, 12),
            HRFlowable(color=colors.HexColor("#CBD5E1"), width="100%"),
            Spacer(1, 12),
        ]
    )

    for entry in summary.daily_entries:
        story.extend(render_entry_for_pdf(entry, styles))

    story.extend(
        [
            Paragraph("Weekly Summary", styles["SectionTitle"]),
            Spacer(1, 6),
            Paragraph("Features completed", styles["SubsectionTitle"]),
            bullet_flowable(summary.features_completed, styles["Body"]),
            Spacer(1, 8),
            Paragraph("Bugs fixed", styles["SubsectionTitle"]),
            bullet_flowable(summary.bugs_fixed, styles["Body"]),
            Spacer(1, 8),
            Paragraph("Technical challenges", styles["SubsectionTitle"]),
            bullet_flowable(summary.technical_challenges, styles["Body"]),
            Spacer(1, 8),
            Paragraph("Learnings", styles["SubsectionTitle"]),
            bullet_flowable(summary.learnings, styles["Body"]),
            Spacer(1, 8),
            Paragraph("Technologies used", styles["SubsectionTitle"]),
            bullet_flowable(summary.technologies, styles["Body"]),
            Spacer(1, 8),
            Paragraph("Weekly achievements", styles["SubsectionTitle"]),
            bullet_flowable(summary.achievements, styles["Body"]),
        ]
    )

    doc.build(
        story,
        onFirstPage=lambda canvas, document: draw_page_chrome(canvas, document, project_name),
        onLaterPages=lambda canvas, document: draw_page_chrome(canvas, document, project_name),
    )


def build_styles():
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="CoverTitle",
            parent=styles["Title"],
            alignment=TA_CENTER,
            fontSize=22,
            leading=28,
            textColor=colors.HexColor("#0F172A"),
        )
    )
    styles.add(
        ParagraphStyle(
            name="CoverSubtitle",
            parent=styles["Heading2"],
            alignment=TA_CENTER,
            fontSize=14,
            leading=18,
            textColor=colors.HexColor("#1D4ED8"),
        )
    )
    styles.add(
        ParagraphStyle(
            name="CoverMeta",
            parent=styles["Normal"],
            alignment=TA_CENTER,
            fontSize=11,
            leading=14,
            textColor=colors.HexColor("#475569"),
        )
    )
    styles.add(
        ParagraphStyle(
            name="CoverFocus",
            parent=styles["Heading3"],
            alignment=TA_CENTER,
            fontSize=13,
            leading=18,
            textColor=colors.HexColor("#0F172A"),
        )
    )
    styles.add(
        ParagraphStyle(
            name="SectionTitle",
            parent=styles["Heading1"],
            fontSize=16,
            leading=20,
            textColor=colors.HexColor("#0F172A"),
            spaceAfter=4,
        )
    )
    styles.add(
        ParagraphStyle(
            name="SubsectionTitle",
            parent=styles["Heading3"],
            fontSize=11,
            leading=14,
            textColor=colors.HexColor("#1E3A8A"),
        )
    )
    styles.add(
        ParagraphStyle(
            name="DayTitle",
            parent=styles["Heading2"],
            fontSize=13,
            leading=17,
            textColor=colors.HexColor("#0F172A"),
        )
    )
    styles.add(
        ParagraphStyle(
            name="Body",
            parent=styles["BodyText"],
            fontSize=10,
            leading=14,
            textColor=colors.HexColor("#1F2937"),
        )
    )
    styles.add(
        ParagraphStyle(
            name="SmallLabel",
            parent=styles["BodyText"],
            fontSize=9,
            leading=12,
            textColor=colors.HexColor("#475569"),
        )
    )
    return styles


def render_entry_for_pdf(entry: DailyEntry, styles) -> list:
    return [
        Paragraph(
            f"{entry.entry_date:%A, %d %B %Y} - Week {entry.week_number:02d}",
            styles["DayTitle"],
        ),
        Paragraph(f"Phase: {entry.phase} | Focus: {entry.focus}", styles["SmallLabel"]),
        Spacer(1, 5),
        Paragraph("Tasks performed", styles["SubsectionTitle"]),
        bullet_flowable(entry.tasks, styles["Body"]),
        Spacer(1, 4),
        Paragraph("Technologies used", styles["SubsectionTitle"]),
        bullet_flowable(entry.technologies, styles["Body"]),
        Spacer(1, 4),
        Paragraph("Issue encountered", styles["SubsectionTitle"]),
        Paragraph(entry.issue, styles["Body"]),
        Spacer(1, 4),
        Paragraph("Solution implemented", styles["SubsectionTitle"]),
        Paragraph(entry.solution, styles["Body"]),
        Spacer(1, 4),
        Paragraph("Learnings", styles["SubsectionTitle"]),
        Paragraph(entry.learning, styles["Body"]),
        Spacer(1, 4),
        Paragraph(f"Time spent: {entry.time_spent_hours:.1f} hours", styles["SmallLabel"]),
        Spacer(1, 10),
        HRFlowable(color=colors.HexColor("#E2E8F0"), width="100%"),
        Spacer(1, 10),
    ]


def bullet_flowable(items: list[str], style):
    return ListFlowable(
        [ListItem(Paragraph(item, style)) for item in items],
        bulletType="bullet",
        start="circle",
        leftPadding=14,
    )


def draw_page_chrome(canvas, document, project_name: str) -> None:
    page_number = canvas.getPageNumber()
    width, height = A4

    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#CBD5E1"))
    canvas.line(18 * mm, height - 14 * mm, width - 18 * mm, height - 14 * mm)
    canvas.setFont("Helvetica", 9)
    canvas.setFillColor(colors.HexColor("#475569"))
    canvas.drawString(18 * mm, height - 10 * mm, project_name)
    canvas.drawRightString(width - 18 * mm, 10 * mm, f"Page {page_number}")
    canvas.restoreState()


def to_markdown_list(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items)
