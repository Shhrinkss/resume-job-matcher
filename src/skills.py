"""The skills list and the matching logic.

This is a curated list, not magic: if a skill is not written here,
the tool will not find it. Each skill can have a few spellings,
for example "scikit-learn" is also written as "sklearn".
"""

import re

# canonical name -> other ways people write it
SKILLS: dict[str, list[str]] = {
    "python": ["python"],
    "sql": ["sql"],
    "mysql": ["mysql"],
    "postgresql": ["postgresql", "postgres"],
    "mongodb": ["mongodb", "mongo db"],
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "matplotlib": ["matplotlib"],
    "seaborn": ["seaborn"],
    "scikit-learn": ["scikit-learn", "scikit learn", "sklearn"],
    "machine learning": ["machine learning"],
    "deep learning": ["deep learning"],
    "natural language processing": ["natural language processing", "nlp"],
    "data analysis": ["data analysis", "data analytics"],
    "data visualization": ["data visualization", "data visualisation"],
    "statistics": ["statistics", "statistical analysis"],
    "excel": ["excel", "microsoft excel", "ms excel"],
    "power bi": ["power bi", "powerbi"],
    "tableau": ["tableau"],
    "tensorflow": ["tensorflow"],
    "pytorch": ["pytorch"],
    "fastapi": ["fastapi"],
    "flask": ["flask"],
    "django": ["django"],
    "rest api": ["rest api", "restful api", "rest apis"],
    "html": ["html"],
    "css": ["css"],
    "javascript": ["javascript"],
    "java": ["java"],
    "c++": ["c++"],
    "c": ["c"],
    "git": ["git"],
    "github": ["github"],
    "linux": ["linux"],
    "communication": ["communication"],
    "teamwork": ["teamwork", "team work"],
    "problem solving": ["problem solving", "problem-solving"],
    "time management": ["time management"],
}


def _pattern(alias: str) -> re.Pattern:
    """Match a whole skill name, not part of a bigger word.

    This is why "java" does not match inside "javascript", and why
    "sql" still matches in a sentence like "I know SQL, Python and Excel".
    The extra lookarounds handle things like "c++".
    """
    return re.compile(r"(?<!\w)" + re.escape(alias) + r"(?![\w+])")


# Compile once when the module loads instead of on every call.
_PATTERNS = {
    skill: [_pattern(alias) for alias in aliases] for skill, aliases in SKILLS.items()
}


def extract_skills(text: str) -> list[str]:
    """Return the skills found in `text`, in the order of the skills list."""
    lowered = text.lower()
    found = []
    for skill, patterns in _PATTERNS.items():
        if any(pattern.search(lowered) for pattern in patterns):
            found.append(skill)
    return found
