document.addEventListener(
    "DOMContentLoaded",
    initializePage
);


async function initializePage() {
    const spreadsheetSwitch = document.getElementById(
        "spreadsheet-switch"
    );

    const switchStatus = document.getElementById(
        "switch-status"
    );

    const spreadsheetUrl = document.getElementById(
        "spreadsheet-url"
    );

    const errorMessage = document.getElementById(
        "error-message"
    );

    /*
    HTML側に必要な要素がなかった場合
    */
    if (
        !spreadsheetSwitch
        || !switchStatus
        || !spreadsheetUrl
        || !errorMessage
    ) {
        console.error(
            "画面の設定用HTML要素が見つかりません"
        );
        return;
    }

    /*
    トグルの表示を更新する
    */
    function updateSwitchDisplay() {
        if (spreadsheetSwitch.checked) {
            switchStatus.textContent = "ON";
            spreadsheetUrl.disabled = false;
        } else {
            switchStatus.textContent = "OFF";
            spreadsheetUrl.disabled = true;
        }
    }

    /*
    エラーを表示する
    */
    function showError(message) {
        errorMessage.textContent = message;
    }

    /*
    エラーを消す
    */
    function clearError() {
        errorMessage.textContent = "";
    }

    /*
    設定をFlaskへ送信する
    */
    async function saveConfig() {
        const config = {
            spreadsheet_url:
                spreadsheetUrl.value.trim(),

            spreadsheet_on_off:
                spreadsheetSwitch.checked
        };

        const response = await fetch(
            "/api/config",
            {
                method: "POST",

                headers: {
                    "Content-Type":
                        "application/json"
                },

                body: JSON.stringify(config)
            }
        );

        let result;

        try {
            result = await response.json();
        } catch {
            throw new Error(
                "サーバーから正しいJSONが返されませんでした"
            );
        }

        if (!response.ok) {
            throw new Error(
                result.message
                || "設定を保存できませんでした"
            );
        }

        return result;
    }

    /*
    起動時にconfig.txtを読み込む
    */
    async function loadConfig() {
        try {
            clearError();

            const response = await fetch(
                "/api/config"
            );

            let result;

            try {
                result = await response.json();
            } catch {
                throw new Error(
                    "サーバーから正しいJSONが返されませんでした"
                );
            }

            if (!response.ok) {
                throw new Error(
                    result.message
                    || "設定を読み込めませんでした"
                );
            }

            spreadsheetSwitch.checked = Boolean(
                result.config.spreadsheet_on_off
            );

            spreadsheetUrl.value = (
                result.config.spreadsheet_url
                || ""
            );

            updateSwitchDisplay();

        } catch (error) {
            showError(
                `設定の読み込みエラー：${error.message}`
            );
        }
    }

    /*
    トグル変更時
    */
    spreadsheetSwitch.addEventListener(
        "change",
        async () => {
            const previousValue =
                !spreadsheetSwitch.checked;

            updateSwitchDisplay();
            clearError();

            spreadsheetSwitch.disabled = true;

            try {
                await saveConfig();

            } catch (error) {
                /*
                保存に失敗したら変更前に戻す
                */
                spreadsheetSwitch.checked =
                    previousValue;

                updateSwitchDisplay();

                showError(
                    `設定の保存エラー：${error.message}`
                );

            } finally {
                spreadsheetSwitch.disabled = false;
            }
        }
    );

    /*
    URL欄からカーソルが外れたときに保存
    */
    spreadsheetUrl.addEventListener(
        "change",
        async () => {
            clearError();
            spreadsheetUrl.disabled = true;

            try {
                await saveConfig();

            } catch (error) {
                showError(
                    `URLの保存エラー：${error.message}`
                );

            } finally {
                /*
                トグルがONの場合のみ入力可能に戻す
                */
                spreadsheetUrl.disabled =
                    !spreadsheetSwitch.checked;
            }
        }
    );

    await loadConfig();
}

const exitButton = document.getElementById(
    "exit-button"
);

const startPage = document.getElementById(
    "start-page"
);

let loadingTimer = null;
let loadingDotCount = 0;


function clearError() {
    const errorMessage = document.getElementById(
        "error-message"
    );

    if (errorMessage) {
        errorMessage.textContent = "";
    }
}


exitButton.addEventListener(
    "click",
    executeLearningData
);


async function executeLearningData() {
    if (loadingTimer !== null) {
        return;
    }

    clearError();

    exitButton.disabled = true;

    startLoadingAnimation();

    try {
        const response = await fetch(
            "/api/create-learning-data",
            {
                method: "POST",
                headers: {
                    "Content-Type":
                        "application/json"
                }
            }
        );

        const result = await response.json();

        const errorStatus = Number(
            result.error_status
        );

        const errorMessage = (
            result.error_message || ""
        );

        const learningData = result.learning_data || {};

        for (const key of [
            "today_word",
            "english",
            "quiz",
            "translation"
        ]) {
            const value = learningData[key] || result[key] || "";
            sessionStorage.setItem(key, value);
        }

        sessionStorage.setItem(
            "learning_error_status",
            String(errorStatus)
        );
        sessionStorage.setItem(
            "learning_result_message",
            errorMessage
        );

        /*
        正常終了
        */
        if (errorStatus === 0) {
            sessionStorage.removeItem(
                "learning_error_message"
            );

            await moveToSecondPage();
            return;
        }

        /*
        Spreadsheetなど一部だけ失敗
        */
        if (errorStatus === 1) {
            sessionStorage.setItem(
                "learning_error_message",
                errorMessage
            );

            await moveToSecondPage();
            return;
        }

        /*
        データ生成そのものに失敗
        */
        showFullScreenError(
            errorMessage
            || "学習データの生成に失敗しました"
        );

    } catch (error) {
        showFullScreenError(
            `通信エラー：${error.message}`
        );

    } finally {
        stopLoadingAnimation();

        exitButton.disabled = false;
        exitButton.textContent = "Exit";
    }
}

function startLoadingAnimation() {
    loadingDotCount = 0;

    exitButton.textContent = "Load";

    loadingTimer = window.setInterval(
        () => {
            loadingDotCount =
                (loadingDotCount + 1) % 4;

            const dots = "・".repeat(
                loadingDotCount
            );

            exitButton.textContent =
                `Load${dots}`;
        },
        500
    );
}


function stopLoadingAnimation() {
    if (loadingTimer !== null) {
        clearInterval(loadingTimer);
        loadingTimer = null;
    }

    loadingDotCount = 0;
}

function moveToSecondPage() {
    return new Promise(
        (resolve) => {
            startPage.classList.add(
                "page-exit"
            );

            window.setTimeout(
                () => {
                    window.location.href =
                        "/today-word";

                    resolve();
                },
                700
            );
        }
    );
}

function showFullScreenError(message) {
    let overlay = document.getElementById(
        "full-screen-error"
    );

    if (!overlay) {
        overlay = document.createElement("div");

        overlay.id = "full-screen-error";
        overlay.className =
            "full-screen-error";

        const errorBox =
            document.createElement("div");

        errorBox.className =
            "full-screen-error-box";

        const errorText =
            document.createElement("p");

        errorText.textContent = message;

        errorBox.appendChild(errorText);

        overlay.appendChild(errorBox);

        document.body.appendChild(overlay);
    }

    window.setTimeout(
        () => {
            overlay.remove();
            exitButton.textContent = "Exit";
        },
        4000
    );
}

