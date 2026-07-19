from flask import (
    Flask,
    jsonify,
    render_template,
    request
)

from data_operation import load_config, load_latest_learning_data, save_config
from exit import create_learning_data


app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/today-word")
def today_word_page():
    return render_template("today_word.html")


@app.route("/learning")
def learning_page():
    return render_template("learning.html")


@app.route("/api/config", methods=["GET"])
def get_config():
    try:
        config = load_config()

        return jsonify({
            "status": "success",
            "config": {
                "spreadsheet_url": config.get(
                    "spreadsheet_url",
                    ""
                ),
                "spreadsheet_on_off": config.get(
                    "spreadsheet_on_off",
                    False
                )
            }
        })

    except Exception as error:
        return jsonify({
            "status": "error",
            "message":
                f"設定の読み込みに失敗しました：{error}"
        }), 500


@app.route("/api/config", methods=["POST"])
def update_config():
    try:
        request_data = request.get_json(
            silent=True
        )

        if not isinstance(request_data, dict):
            return jsonify({
                "status": "error",
                "message": "設定データが送信されていません"
            }), 400

        spreadsheet_url = str(
            request_data.get(
                "spreadsheet_url",
                ""
            )
        ).strip()

        spreadsheet_on_off = request_data.get(
            "spreadsheet_on_off",
            False
        )

        if not isinstance(
            spreadsheet_on_off,
            bool
        ):
            return jsonify({
                "status": "error",
                "message":
                    "spreadsheet_on_offはbool型で送信してください"
            }), 400

        current_config = load_config()

        current_config["spreadsheet_url"] = (
            spreadsheet_url
        )

        current_config["spreadsheet_on_off"] = (
            spreadsheet_on_off
        )

        saved, message = save_config(
            current_config
        )

        if not saved:
            return jsonify({
                "status": "error",
                "message": message
            }), 500

        return jsonify({
            "status": "success",
            "message": message,
            "config": current_config
        })

    except Exception as error:
        return jsonify({
            "status": "error",
            "message":
                f"設定の保存に失敗しました：{error}"
        }), 500


@app.route(
    "/api/create-learning-data",
    methods=["POST"]
)
def create_learning_data_api():
    """
    1ページ目のExitボタンが押された時だけ実行する。
    """

    try:
        error_status, error_message = (
            create_learning_data()
        )

        learning_data = (
            load_latest_learning_data()
            if error_status in (0, 1)
            else {}
        )

        return jsonify({
            "error_status": error_status,
            "error_message": error_message,
            "learning_data": learning_data,
            **learning_data
        })

    except Exception as error:
        return jsonify({
            "error_status": 2,
            "error_message":
                "学習データの生成中にエラーが発生しました："
                f"{error}"
        }), 500


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
