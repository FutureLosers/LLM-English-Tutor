from keyword_operation import get_random_today_keyword, get_random_English_Sentence
from output_utils import safe_print



def create_today_word() -> str:
    keyword = get_random_today_keyword()

    prompt = (
        f"以下の条件に合う偉人を1人選び、その人物の言葉または考え方をもとに、"
        f"今日を前向きに過ごすための短い一言を日本語で作成してください。\n\n"

        f"場所：{keyword['country']}\n"
        f"時代：{keyword['era']}\n"
        f"ジャンル：{keyword['field']}\n\n"

        f"出力ルール：\n"
        f"・今日の一言は日本語で作成する\n"
        f"・50文字以内を目安にする\n"
        f"・説明や人物紹介は出力しない\n"
        f"・必ず次の形式だけで出力する\n"
        f"・指定したタグ以外の角括弧は使用しない\n\n"

        f"[今日の一言]ここに一言を入れる[/今日の一言]"
    )

    safe_print(prompt)

    return prompt

def create_english_sentence(keyword) -> str:

    keyword =  get_random_English_Sentence()

    prompt = (
        f"以下の条件を使って、英語学習用の英文を作成してください。\n\n"

        f"場所：{keyword['country']}\n"
        f"時代：{keyword['era']}\n"
        f"ジャンル：{keyword['field']}\n"

        f"英文の条件：\n"
        f"・英語学習者向けの自然な英文にする\n"
        f"・全体を英語で約450～550文字にする\n"
        f"・文字数には空白と記号を含める\n"
        f"・複数の文で構成してよい\n"
        f"・文章の途中では絶対に終了しない\n"
        f"・最後の英文を必ず完全な文にする\n"
        f"・最後は必ずピリオド、疑問符、感嘆符のいずれかで終える\n"
        f"・文章が550文字を超えそうな場合は、途中で切らず、内容を短く調整する\n"
        f"・指定した形式以外の文章は出力しない\n"
        f"・指定したタグ以外の角括弧は使用しない\n"
        f"・開始タグと終了タグを必ず出力する\n\n"

        f"出力形式：\n"
        f"[英文]ここに完成した英文を入れる[/英文]"
    )

    safe_print(prompt)

    return prompt


def create_quiz(english_text: str) -> str:
    prompt = (
        f"以下の条件を使って、英文に記載された内容から一問クイズを作成してください\n\n"

        f"英文：{english_text}\n"

        f"クイズの条件：\n"
        f"・問題文は約30～50文字にする\n"
        f"・文字数には空白と記号を含める\n"
        f"・複数の文で構成してよい\n"
        f"・文章の途中では絶対に終了しない\n"
        f"・最後の英文を必ず完全な文にする\n"
        f"・最後は必ずピリオド、疑問符、感嘆符のいずれかで終える\n"
        f"・文章が50文字を超えそうな場合は、途中で切らず、内容を短く調整する\n"
        f"・指定した形式以外の文章は出力しない\n"
        f"・指定したタグ以外の角括弧は使用しない\n"
        f"・開始タグと終了タグを必ず出力する\n\n"

        f"出力形式：\n"
        f"[クイズ]ここに作成したクイズを入れる[/クイズ]"
    )

    safe_print(prompt)

    return prompt

