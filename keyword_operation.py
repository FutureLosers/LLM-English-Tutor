import random
import pandas as pd
import re


def get_random_today_keyword() -> dict:
    df = pd.read_csv("Today_Keyword.csv")

    return {
        "country": select_random_row(df, 0),
        "era": select_random_row(df, 1),
        "field": select_random_row(df, 2)
    }


def get_random_English_Sentence() -> dict:
    df = pd.read_csv("Today_Keyword.csv")

    return {
        "country": select_random_row(df, 0),
        "era": select_random_row(df, 1),
        "field": select_random_row(df, 2)
    }


def validate_english(english_text: str) -> bool:
    text = english_text.strip()

    if not text.endswith((".", "?", "!")):
        return False

    return True


def extract_tag_content(text: str, tag_name: str) -> str:
    pattern = rf"\[{re.escape(tag_name)}\](.*?)\[/\s*{re.escape(tag_name)}\]"

    match = re.search(
        pattern,
        text,
        re.DOTALL
    )

    if match is None:
        raise ValueError(f"{tag_name}を取得できませんでした")

    return match.group(1).strip()


def select_random_row(df, setting_column: int) -> str:
    col = df.columns[setting_column]

    count = df[col].count()

    row = random.randint(0, count - 1)

    word = df[col].iloc[row]

    return word
