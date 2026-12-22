# Resume Job Matcher

A small command-line tool that compares a resume with a job
description. It tells you which skills from the job are already in the
resume, which ones are missing, and how similar the two texts are
overall.

I built this while learning Python and data analytics, mostly to
understand how simple NLP ideas like TF-IDF actually work on real text
instead of only reading about them.

## Features

- Reads a resume from a `.txt` or `.pdf` file (PDF text is extracted
  with pypdf)
- Extracts skills from a curated skills list, including multi-word
  skills like "machine learning" and common spellings like "sklearn"
  for scikit-learn or "powerbi" for Power BI
- Word-boundary matching, so "java" is not matched inside
  "javascript"
- TF-IDF cosine similarity score between the resume and the job
  description, using scikit-learn
- A clear report: similarity score, skill coverage, matched skills,
  and missing skills
- Optional markdown report file with `--output`

## Tech stack

- Python 3.10+
- scikit-learn for TF-IDF and cosine similarity
- pypdf for reading PDF resumes
- pytest for tests

## Setup

```bash
git clone https://github.com/Shhrinkss/resume-job-matcher.git
cd resume-job-matcher
python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

Try it with the sample files included in the repo (both are fictional
samples made for testing):

```bash
python -m src.cli --resume data/sample_resume.txt --job data/sample_job.txt
```

Example output:

```text
Resume vs Job Match Report
============================
Text similarity (TF-IDF): 0.26 / 1.00
Skill coverage: 9/13 job skills found (69%)

Matched skills:
  python, sql, pandas, machine learning, data analysis, statistics, excel, git, communication

Missing skills (in the job, not in the resume):
  data visualization, power bi, tableau, problem solving
```

To also save the report as a markdown file:

```bash
python -m src.cli --resume my_resume.pdf --job job_description.txt --output report.md
```

## How it works

1. The resume and job description are read as plain text.
2. Skills are found by matching a curated list in `src/skills.py`
   against the text. To support a new skill, add it to that list —
   each skill can have a few spellings.
3. Both texts are converted to TF-IDF vectors with scikit-learn, and
   cosine similarity gives a score between 0 and 1 for how similar
   the wording is.
4. Matched skills are the job skills that appear in the resume;
   missing skills are the job skills that do not.

One honest limitation: this only finds skills that are in the curated
list and written in the text. It does not understand experience level
or synonyms beyond the spellings I added, and a scanned PDF with no
real text in it cannot be read.

## Running the tests

```bash
python -m pytest
```

## Project structure

```text
resume-job-matcher/
├── src/
│   ├── cli.py       # command-line entry point
│   ├── matcher.py   # similarity score, matched/missing skills, reports
│   ├── reader.py    # reading .txt and .pdf files
│   └── skills.py    # curated skills list and extraction
├── data/
│   ├── sample_resume.txt   # fictional sample resume
│   └── sample_job.txt      # fictional sample job description
├── tests/
│   └── test_matcher.py
├── requirements.txt
└── README.md
```

## What I learned

TF-IDF makes more sense once you see it on your own text: common words
count for very little, and the skill words carry most of the score.
I also learned that a lot of "NLP" work is careful text handling —
word boundaries, spelling variants, and files that do not contain the
text you expect.

## Author

**Rinku Kumawat** — second-year BCA student at Avantika University,
Ujjain, learning Python and data analytics.
GitHub: [@Shhrinkss](https://github.com/Shhrinkss)

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
