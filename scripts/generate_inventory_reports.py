from __future__ import annotations

import json
from dataclasses import asdict
from datetime import date
from pathlib import Path

from diary_generator.content import build_weekly_summaries, generate_entries
from diary_generator.exporters import (
    build_weekly_pdf,
    load_template,
    render_daily_markdown,
    render_weekly_summary_markdown,
    write_text_file,
)
from diary_generator.models import ProjectConfig, ProjectPhase


ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config" / "inventory_ecommerce_project.json"
DAILY_TEMPLATE_PATH = ROOT / "templates" / "daily_entry.md.tpl"
WEEKLY_TEMPLATE_PATH = ROOT / "templates" / "weekly_summary.md.tpl"
LOGO_PATH = ROOT / "logo.jpeg"


def main() -> None:
    config = load_config(CONFIG_PATH)
    daily_template = load_template(DAILY_TEMPLATE_PATH)
    weekly_template = load_template(WEEKLY_TEMPLATE_PATH)

    entries = generate_entries(config)
    summaries = build_weekly_summaries(config, entries)

    output_dirs = {
        key: ROOT / relative_path for key, relative_path in config.output_directories.items()
    }
    for path in output_dirs.values():
        path.mkdir(parents=True, exist_ok=True)

    for entry in entries:
        content = render_daily_markdown(daily_template, config.project_name, entry)
        output_path = output_dirs["daily_diary"] / f"{entry.entry_date.isoformat()}.md"
        write_text_file(output_path, content)

    for summary in summaries:
        markdown = render_weekly_summary_markdown(weekly_template, config.project_name, summary)
        markdown_path = output_dirs["summaries"] / f"Week-{summary.week_number:02d}.md"
        pdf_path = output_dirs["weekly_reports"] / f"Week-{summary.week_number:02d}.pdf"
        write_text_file(markdown_path, markdown)
        build_weekly_pdf(config.project_name, summary, pdf_path, LOGO_PATH if LOGO_PATH.exists() else None)

    manifest = build_manifest(config, entries, summaries)
    write_text_file(ROOT / "generation-manifest.json", json.dumps(manifest, indent=2))
    write_text_file(ROOT / "IMPLEMENTATION_REPORT.md", render_implementation_report(entries, summaries))

    print(f"Generated {len(entries)} daily entries, {len(summaries)} weekly summaries, and {len(summaries)} PDFs.")


def load_config(path: Path) -> ProjectConfig:
    payload = json.loads(path.read_text(encoding="utf-8"))
    phases = [
        ProjectPhase(
            name=item["name"],
            week_start=item["week_start"],
            week_end=item["week_end"],
            goals=item["goals"],
        )
        for item in payload["phases"]
    ]

    return ProjectConfig(
        project_name=payload["project_name"],
        start_date=date.fromisoformat(payload["start_date"]),
        end_date=date.fromisoformat(payload["end_date"]),
        output_directories=payload["output_directories"],
        technology_stack=payload["technology_stack"],
        phases=phases,
    )


def build_manifest(config: ProjectConfig, entries, summaries) -> dict:
    return {
        "project_name": config.project_name,
        "start_date": config.start_date.isoformat(),
        "end_date": config.end_date.isoformat(),
        "daily_entry_count": len(entries),
        "weekly_summary_count": len(summaries),
        "weekly_pdf_count": len(summaries),
        "daily_files": [f"daily-diary/{entry.entry_date.isoformat()}.md" for entry in entries],
        "summary_files": [f"summaries/Week-{summary.week_number:02d}.md" for summary in summaries],
        "weekly_pdf_files": [f"weekly-reports/Week-{summary.week_number:02d}.pdf" for summary in summaries],
        "phases": [asdict(phase) for phase in config.phases],
    }


def render_implementation_report(entries, summaries) -> str:
    created_files = [
        "config/inventory_ecommerce_project.json",
        "docs/CODEBASE_ANALYSIS.md",
        "templates/daily_entry.md.tpl",
        "templates/weekly_summary.md.tpl",
        "scripts/diary_generator/__init__.py",
        "scripts/diary_generator/models.py",
        "scripts/diary_generator/content.py",
        "scripts/diary_generator/exporters.py",
        "scripts/generate_inventory_reports.py",
        "daily-diary/*.md",
        "summaries/Week-XX.md",
        "weekly-reports/Week-XX.pdf",
        "generation-manifest.json",
    ]
    modified_files = [
        "None of the legacy source files were modified; the new pipeline was added alongside them.",
    ]
    assumptions = [
        "The project uses a Python/FastAPI/PostgreSQL-centered backend stack because the original repo did not define an application stack.",
        "Weekly reports are grouped into consecutive 7-day windows starting on 23 January 2026, so Week 19 is a partial week ending on 01 June 2026.",
        "Daily diary files are generated for every calendar day in the requested range, with weekends represented by lighter review, validation, and documentation work.",
        "The original index viewer was left intact because it is a working static browser UI and not part of the export pipeline itself.",
    ]

    lines = [
        "# Final Implementation Report",
        "",
        "## Simple explanation",
        "",
        "The repository now includes an actual generation pipeline instead of only static PDF files.",
        "It can create daily diary markdown files, weekly summaries, and weekly PDFs for the new Inventory & E-commerce Management System project.",
        "",
        "## Industry explanation",
        "",
        "In software engineering terms, the repo now has a reproducible content-generation and export workflow with config, data models, export utilities, and generated artifacts.",
        "",
        "## Files created",
        "",
    ]
    lines.extend(f"- {item}" for item in created_files)
    lines.extend(
        [
            "",
            "## Files modified",
            "",
        ]
    )
    lines.extend(f"- {item}" for item in modified_files)
    lines.extend(
        [
            "",
            "## Counts",
            "",
            f"- Number of diary entries: {len(entries)}",
            f"- Number of weekly reports: {len(summaries)}",
            f"- Number of PDFs generated: {len(summaries)}",
            "",
            "## Assumptions made",
            "",
        ]
    )
    lines.extend(f"- {item}" for item in assumptions)
    lines.extend(
        [
            "",
            "## Developer thinking note",
            "",
            "The main design choice was to build a small generator framework instead of manually writing hundreds of output lines.",
            "That is closer to how developers work in industry: repetitive content should come from a controlled pipeline so it can be regenerated, reviewed, and adjusted safely.",
        ]
    )
    return "\n".join(lines)


if __name__ == "__main__":
    main()
