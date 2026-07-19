from data_operation import save_to_excel, save_to_spreadsheet,preparation_learning_data
from llm_api import create_generated_content
from output_utils import safe_print


def create_learning_data() -> tuple[int, str]:
    """
    学習データを生成し、Excelとスプレッドシートへ保存する。

    Returns:
        tuple:
            error_status:
                0 = 正常終了
                1 = スプレッドシート保存失敗
                2 = 生成処理またはExcel保存失敗
            error_message:
                処理結果のメッセージ
    """

    config, Number, Time = preparation_learning_data()

    generated_data, error_status, error_message = (
        create_generated_content()
    )

    if error_status != 0:
        safe_print(error_message)
        return error_status, error_message

    data = {
        "NO": Number,
        "Time": Time,
        "today_word": generated_data["today_word"],
        "english": generated_data["english"],
        "quiz": generated_data["quiz"],
        "translation": generated_data["translation"],
        "keyword": generated_data["keyword"]
    }

    excel_saved, excel_message = save_to_excel(data)

    if not excel_saved:
        error_status = 2
        error_message = excel_message

        return error_status, error_message

    spreadsheet_saved, spreadsheet_message = save_to_spreadsheet(
        data,
        config["spreadsheet_url"],
        config["spreadsheet_on_off"]
    )

    if not spreadsheet_saved:
        error_status = 1
        error_message = spreadsheet_message

        return error_status, error_message

    error_status = 0
    error_message = "学習データの作成と保存が完了しました"

    return error_status, error_message

if __name__ == "__main__":
    status, message = create_learning_data()

    safe_print("ErrorStatus:", status)
    safe_print("ErrorMessage:", message)

