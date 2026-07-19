import os
import pandas as pd
import requests
from pathlib import Path
from datetime import datetime
from output_utils import safe_print

CONFIG_FILE = Path(__file__).resolve().parent / "config.txt"

def preparation_learning_data():
    """
    学習データ作成前の準備を行う。

    Returns:
        tuple:
            config (dict)
            Number (int)
            Time (str)
    """

    config = load_config()

    df = pd.read_excel(
        "data.xlsx",
        engine="openpyxl"
    )

    Number = int(df["NO"].max()) + 1

    Time = datetime.now().strftime("%Y/%m/%d %H:%M:%S")

    return (
        config,
        Number,
        Time
    )



def save_to_excel(data: dict) -> tuple[bool, str]:
    """
    data.xlsxへ保存する。

    Returns:
        (成功可否, メッセージ)
    """

    file_path = "data.xlsx"

    new_df = pd.DataFrame([data])

    if os.path.exists(file_path):
        try:
            old_df = pd.read_excel(
                file_path,
                engine="openpyxl"
            )

            df = pd.concat(
                [old_df, new_df],
                ignore_index=True
            )

        except (ValueError, OSError):
            safe_print(
                "既存のdata.xlsxを読み込めませんでした。"
                "新しく作成します。"
            )
            df = new_df

    else:
        df = new_df

    try:
        df.to_excel(
            file_path,
            index=False,
            engine="openpyxl"
        )

        message = "data.xlsxに保存しました"

        safe_print(message)

        return True, message

    except PermissionError:
        message = (
            "data.xlsxへ保存できません。"
            "Excelで開いている可能性があります。"
        )

        safe_print(message)

        return False, message

    except Exception as error:
        message = (
            f"Excel保存中にエラーが発生しました：{error}"
        )

        safe_print(message)

        return False, message

def load_latest_learning_data() -> dict[str, str]:
    """data.xlsxの最終行から、直近に生成した学習データを取得する。"""
    df = pd.read_excel("data.xlsx", engine="openpyxl")

    if df.empty:
        return {}

    latest_row = df.iloc[-1]
    learning_data = {}

    for key in ("today_word", "english", "quiz", "translation"):
        value = latest_row.get(key, "")
        learning_data[key] = "" if pd.isna(value) else str(value)

    return learning_data


def save_to_spreadsheet(
    data: dict,
    spreadsheet_url: str,
    spreadsheet_on_off: bool
) -> tuple[bool, str]:
    """
    GASのWebアプリへデータをPOSTする。

    Returns:
        (成功可否, メッセージ)
    """

    if not spreadsheet_on_off:
        message = "スプレッドシートへの保存はOFFです"

        safe_print(message)

        return True, message

    if not spreadsheet_url:
        message = "スプレッドシート送信先URLが設定されていません"

        safe_print(message)

        return False, message

    try:
        response = requests.post(
            spreadsheet_url,
            json=data,
            timeout=30
        )

        response.raise_for_status()

        result = response.json()

        if result.get("status") != "success":

            message = result.get(
                "message",
                "不明なエラー"
            )

            safe_print(
                "スプレッドシート保存エラー：",
                message
            )

            return False, message

        message = (
            f"スプレッドシートへ保存しました。"
            f"NO: {result.get('no')}"
        )

        safe_print(message)

        return True, message

    except requests.exceptions.Timeout:
        message = "スプレッドシートへの接続がタイムアウトしました"

    except requests.exceptions.ConnectionError:
        message = "スプレッドシート送信先へ接続できませんでした"

    except requests.exceptions.HTTPError as error:
        message = f"HTTPエラー：{error}"

    except requests.exceptions.JSONDecodeError:
        message = "GASから正しいJSONが返されませんでした"

    except requests.exceptions.RequestException as error:
        message = f"送信に失敗しました：{error}"

    safe_print(message)

    return False, message

def load_config() -> dict:
    config = {}

    if not CONFIG_FILE.exists():
        return {
            "spreadsheet_url": "",
            "spreadsheet_on_off": False
        }

    with open(
        CONFIG_FILE,
        "r",
        encoding="utf-8"
    ) as file:
        for line in file:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            if "=" not in line:
                continue

            key, value = line.split("=", 1)

            key = key.strip()
            value = value.strip()

            if value.lower() == "true":
                config[key] = True

            elif value.lower() == "false":
                config[key] = False

            else:
                try:
                    config[key] = float(value)

                except ValueError:
                    config[key] = value

    return config


def save_config(config: dict) -> tuple[bool, str]:
    """
    設定内容をconfig.txtへ保存する。

    Returns:
        tuple:
            bool: 保存成功の可否
            str: 結果メッセージ
    """

    try:
        with open(CONFIG_FILE, "w", encoding="utf-8") as file:
            for key, value in config.items():

                if isinstance(value, bool):
                    value = str(value).lower()

                file.write(f"{key}={value}\n")

        return True, "設定を保存しました"

    except OSError as error:
        return False, f"設定の保存に失敗しました：{error}"
