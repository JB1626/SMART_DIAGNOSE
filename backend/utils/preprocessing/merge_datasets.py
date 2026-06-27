import pandas as pd
import os 

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE_DATA_DIR = os.path.join(BASE_DIR, "data", "CoreDatasets")

ORIGINAL_PATH = os.path.join(
    CORE_DATA_DIR,
    "medquad_cleaned_labeled.csv"
)

PARAPHRASE_PATH = os.path.join(
    CORE_DATA_DIR,
    "human_paraphrases.csv"
)

OUTPUT_PATH = os.path.join(
    CORE_DATA_DIR,
    "medquad_augmented.csv"
)

df_original = pd.read_csv(ORIGINAL_PATH)
df_para = pd.read_csv(PARAPHRASE_PATH)

df_para["answer"] = ""
df_para["source"] = "synthetic_paraphrase"
df_para["focus_area"] = ""

df_para = df_para[
    ["question", "answer", "source", "focus_area", "concept_type"]
]

df_original = df_original[
    ["question", "answer", "source", "focus_area", "concept_type"]
]

df_merged = pd.concat([df_original, df_para], ignore_index=True)

df_merged = df_merged.drop_duplicates(subset=["question"], keep="first")

df_merged.to_csv(OUTPUT_PATH, index=False)

