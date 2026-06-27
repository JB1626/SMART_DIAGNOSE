import pandas as pd
import os
import re

BASE_DIR = os.path.dirname(
    os.path.dirname(__file__)
)

CORE_DATA_DIR = os.path.join(BASE_DIR, "data", "CoreDatasets")

INPUT_PATH = os.path.join(
    CORE_DATA_DIR,
    "medquad.csv"
)

OUTPUT_PATH = os.path.join(
    CORE_DATA_DIR,
    "medquad_cleaned_labeled.csv"
)


df = pd.read_csv(INPUT_PATH)

df["question_clean"] = (
    df["question"]
    .astype(str)
    .str.lower()
    .str.strip()
)

df = df.drop_duplicates(subset=["question_clean"], keep="first")

placeholders = {"", "na", "n/a", "null", "---", "--", "none"}
df = df[~df["question_clean"].isin(placeholders)]

QUESTION_WORDS_REGEX = r"\b(?:what|why|how|when|where|who|which)\b"
mask_heading = (
    ~df["question_clean"].str.contains(r"\?") &
    ~df["question_clean"].str.contains(QUESTION_WORDS_REGEX, regex=True)
)
df = df[~mask_heading]

CONCEPT_RULES = [
    ("Symptoms", [
        r"\bsymptoms\b",
        r"\bsigns\b",
        r"\bhow does .* present\b"
    ]),
    ("Diagnosis", [
        r"\bdiagnos",
        r"\bhow is .* diagnosed\b",
        r"\btests\b",
        r"\bexamination\b"
    ]),
    ("Treatment", [
        r"\btreat",
        r"\btherap",
        r"\bmanag",
        r"\bmedicat",
        r"\bsurg"
    ]),
    ("Complications", [
        r"\bcomplications\b",
        r"\bprognosis\b",
        r"\boutcome\b",
        r"\bwhat happens if\b"
    ]),
    ("Prevention", [
        r"\bprevent\b",
        r"\bavoid\b",
        r"\bwhen should\b",
        r"\bseek medical\b"
    ]),
    ("Causes", [
        r"\bwhat causes\b",
        r"\bwhy does\b",
        r"\brisk factors\b",
        r"\bcause of\b",
        r"\blead to\b"
    ]),
    ("Definition", [
        r"\bwhat is\b",
        r"\bwhat are\b",
        r"\bdefine\b",
        r"\bmeaning of\b"
    ])
]

def assign_concept(question):
    for concept, patterns in CONCEPT_RULES:
        for pattern in patterns:
            if re.search(pattern, question):
                return concept
    return "Other"

df["concept_type"] = df["question_clean"].apply(assign_concept)

df = df.drop(columns=["question_clean"])

df.to_csv(OUTPUT_PATH, index=False)
