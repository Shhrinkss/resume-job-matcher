"""Comparing a resume with a job description.

Two things are measured:
1. TF-IDF cosine similarity between the two texts (how similar the
   wording is overall).
2. Which known skills from the job description appear in the resume,
   and which ones are missing.
"""

from dataclasses import dataclass, field

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.skills import extract_skills


@dataclass
class MatchResult:
    similarity: float  # 0.0 to 1.0
    resume_skills: list[str] = field(default_factory=list)
    job_skills: list[str] = field(default_factory=list)
    matched_skills: list[str] = field(default_factory=list)
    missing_skills: list[str] = field(default_factory=list)

    @property
    def skill_coverage(self) -> float:
        """Share of the job's skills that the resume already has."""
        if not self.job_skills:
            return 0.0
        return len(self.matched_skills) / len(self.job_skills)


def text_similarity(text_a: str, text_b: str) -> float:
    """TF-IDF cosine similarity between two texts, between 0 and 1."""
    if not text_a.strip() or not text_b.strip():
        return 0.0
    try:
        vectors = TfidfVectorizer(stop_words="english").fit_transform([text_a, text_b])
    except ValueError:
        # Happens when the texts are only stop words like "the and of".
        return 0.0
    score = cosine_similarity(vectors[0], vectors[1])[0][0]
    # Rounding can push this a tiny bit outside 0-1, so clamp it.
    return float(max(0.0, min(1.0, score)))


def match_resume_to_job(resume_text: str, job_text: str) -> MatchResult:
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)
    matched = [skill for skill in job_skills if skill in resume_skills]
    missing = [skill for skill in job_skills if skill not in resume_skills]
    return MatchResult(
        similarity=text_similarity(resume_text, job_text),
        resume_skills=resume_skills,
        job_skills=job_skills,
        matched_skills=matched,
        missing_skills=missing,
    )


def format_report(result: MatchResult) -> str:
    """Plain-text report for the terminal."""
    lines = [
        "Resume vs Job Match Report",
        "=" * 28,
        f"Text similarity (TF-IDF): {result.similarity:.2f} / 1.00",
        f"Skill coverage: {len(result.matched_skills)}/{len(result.job_skills)} "
        f"job skills found ({result.skill_coverage:.0%})",
        "",
        "Matched skills:",
        "  " + (", ".join(result.matched_skills) or "none found"),
        "",
        "Missing skills (in the job, not in the resume):",
        "  " + (", ".join(result.missing_skills) or "none, nice work"),
        "",
        "All skills found in the resume:",
        "  " + (", ".join(result.resume_skills) or "none found"),
    ]
    return "\n".join(lines)


def format_markdown_report(result: MatchResult) -> str:
    """Same report as markdown, for saving to a file."""
    def bullet_list(skills: list[str]) -> str:
        if not skills:
            return "- none\n"
        return "".join(f"- {skill}\n" for skill in skills)

    return (
        "# Resume vs Job Match Report\n\n"
        f"- **Text similarity (TF-IDF):** {result.similarity:.2f} / 1.00\n"
        f"- **Skill coverage:** {len(result.matched_skills)}/{len(result.job_skills)} "
        f"job skills found ({result.skill_coverage:.0%})\n\n"
        "## Matched skills\n\n"
        f"{bullet_list(result.matched_skills)}\n"
        "## Missing skills\n\n"
        f"{bullet_list(result.missing_skills)}\n"
        "## All skills found in the resume\n\n"
        f"{bullet_list(result.resume_skills)}"
    )
