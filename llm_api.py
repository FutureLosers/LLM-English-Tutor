import requests
from deep_translator import GoogleTranslator

from keyword_operation import get_random_today_keyword, get_random_English_Sentence, extract_tag_content, \
    validate_english
from llm_create import create_today_word, create_english_sentence, create_quiz
from output_utils import safe_print

URL = "http://192.168.11.4:1234/v1/chat/completions"
MODEL = "openai/gpt-oss-20b"


def call_llm(prompt: str):
    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.7,
        "max_tokens": 1000
    }

    response = requests.post(URL, json=payload, timeout=120)

    safe_print(response.status_code)
    safe_print(response.text)

    response.raise_for_status()

    result = response.json()["choices"][0]["message"]["content"]

    return result

def get_today_word():
    prompt = create_today_word()
    response_text = call_llm(prompt)
    today_word = extract_tag_content(response_text,"今日の一言")

    safe_print(today_word)
    return today_word

def get_english_sentence(keyword):
    prompt = create_english_sentence(keyword)
    response_text = call_llm(prompt)
    english_text = extract_tag_content(response_text,"英文")

    if validate_english(english_text):
       safe_print(english_text)
       return english_text

    else:
       safe_print("英文の形式または文字数が条件に合いません")
       return None

def get_Quiz(english_text):
    prompt=create_quiz(english_text)
    response_text = call_llm(prompt)
    quiz_text=extract_tag_content( response_text,"クイズ")
    safe_print(quiz_text)
    return quiz_text

def get_translation(english_sentence: str) -> str:
    translation = GoogleTranslator(
        source="en",
        target="ja"
    ).translate(english_sentence)

    safe_print(translation)

    return translation

def create_generated_content() -> tuple[dict | None, int, str]:
    """
    学習用コンテンツを生成する。

    Returns:
        tuple:
            generated_data:
                生成に成功した場合は生成結果の辞書。
                失敗した場合はNone。
            error_status:
                0 = 成功
                2 = 生成処理失敗
            error_message:
                成功時または失敗内容。
    """

    try:
        today_word = get_today_word()

    except Exception as error:
        error_message = (
            "今日の一言の生成に失敗しました："
            f"{error}"
        )
        return None, 2, error_message

    try:
        keyword = get_random_English_Sentence()

    except Exception as error:
        error_message = (
            "キーワードの取得に失敗しました："
            f"{error}"
        )
        return None, 2, error_message

    try:
        english = get_english_sentence(keyword)

    except Exception as error:
        error_message = (
            "英文の生成に失敗しました："
            f"{error}"
        )
        return None, 2, error_message

    try:
        quiz = get_Quiz(english)

    except Exception as error:
        error_message = (
            "クイズの生成に失敗しました："
            f"{error}"
        )
        return None, 2, error_message

    try:
        translation = get_translation(english)

    except Exception as error:
        error_message = (
            "翻訳の生成に失敗しました："
            f"{error}"
        )
        return None, 2, error_message

    generated_data = {
        "today_word": today_word,
        "keyword": keyword,
        "english": english,
        "quiz": quiz,
        "translation": translation
    }

    return generated_data, 0, "学習用コンテンツを生成しました"
