"""Command line entry point.

Example:
    python -m src.cli --resume data/sample_resume.txt --job data/sample_job.txt
"""

import argparse
import sys
from pathlib import Path

from src.matcher import format_markdown_report, format_report, match_resume_to_job
from src.reader import read_text_file


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Compare a resume with a job description and see the skill gap."
    )
    parser.add_argument("--resume", required=True, help="Path to resume (.txt or .pdf)")
    parser.add_argument("--job", required=True, help="Path to job description (.txt or .pdf)")
    parser.add_argument(
        "--output",
        help="Optional: also save the report as a markdown file, e.g. report.md",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    try:
        resume_text = read_text_file(args.resume)
        job_text = read_text_file(args.job)
    except (FileNotFoundError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    result = match_resume_to_job(resume_text, job_text)
    print(format_report(result))

    if args.output:
        Path(args.output).write_text(format_markdown_report(result), encoding="utf-8")
        print(f"\nReport saved to {args.output}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
