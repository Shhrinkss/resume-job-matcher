"""Tests for skill extraction, similarity and file reading."""

import pytest

from src.matcher import match_resume_to_job, text_similarity
from src.reader import read_text_file
from src.skills import extract_skills


def test_extracts_simple_skills():
    skills = extract_skills("I know Python, SQL and Excel.")
    assert skills == ["python", "sql", "excel"]


def test_extracts_multi_word_skills():
    skills = extract_skills("Interested in machine learning and data analysis.")
    assert "machine learning" in skills
    assert "data analysis" in skills


def test_skill_spelling_variants():
    # sklearn / powerbi should be reported under their usual names.
    skills = extract_skills("Used sklearn for a project and powerbi for charts.")
    assert "scikit-learn" in skills
    assert "power bi" in skills


def test_java_does_not_match_inside_javascript():
    skills = extract_skills("I am learning JavaScript.")
    assert "javascript" in skills
    assert "java" not in skills


def test_similarity_is_between_zero_and_one():
    score = text_similarity("python data analysis", "python sql data")
    assert 0.0 <= score <= 1.0


def test_matching_text_scores_higher_than_unrelated_text():
    job = "We need Python, SQL and pandas for data analysis work."
    matching_resume = "I use Python and SQL with pandas for data analysis projects."
    unrelated_resume = "I enjoy cooking, painting and playing football on weekends."

    assert text_similarity(matching_resume, job) > text_similarity(unrelated_resume, job)


def test_empty_text_similarity_is_zero():
    assert text_similarity("", "python sql") == 0.0


def test_matched_and_missing_skills():
    resume = "Skills: Python, SQL, Excel and communication."
    job = "Need Python, SQL, Power BI and machine learning."
    result = match_resume_to_job(resume, job)

    assert result.matched_skills == ["python", "sql"]
    assert result.missing_skills == ["machine learning", "power bi"]
    assert result.skill_coverage == pytest.approx(0.5)


def test_read_txt_file(tmp_path):
    path = tmp_path / "resume.txt"
    path.write_text("Python and SQL", encoding="utf-8")
    assert read_text_file(path) == "Python and SQL"


def test_read_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_text_file(tmp_path / "nope.txt")


def test_read_unsupported_file_type_raises(tmp_path):
    path = tmp_path / "resume.docx"
    path.write_text("hello", encoding="utf-8")
    with pytest.raises(ValueError):
        read_text_file(path)
