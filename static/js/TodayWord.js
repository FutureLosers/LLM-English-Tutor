document.addEventListener(
    "DOMContentLoaded",
    initializeTodayWordPage
);


function initializeTodayWordPage() {
    const todayWordPage =
        document.getElementById(
            "today-word-page"
        );

    const todayWordButton =
        document.getElementById(
            "today-word-button"
        );

    const partialErrorMessage =
        document.getElementById(
            "partial-error-message"
        );

    if (
        !todayWordPage
        || !todayWordButton
        || !partialErrorMessage
    ) {
        console.error(
            "2ページ目のHTML要素が見つかりません"
        );

        return;
    }

    /*
    ErrorStatus=1だった場合の
    メッセージを表示
    */
    const errorMessage =
        sessionStorage.getItem(
            "learning_error_message"
        );

    if (errorMessage) {
        partialErrorMessage.textContent =
            `一部の処理で問題が発生しました：${errorMessage}`;
    }

    /*
    今日の一言をクリックしたら3ページ目へ
    */
    const todayWord = sessionStorage.getItem(
        "today_word"
    );

    todayWordButton.textContent = (
        todayWord || "今日の一言を取得できませんでした"
    );

    todayWordButton.addEventListener(
        "click",
        () => {
            todayWordPage.classList.add(
                "page-exit"
            );

            window.setTimeout(
                () => {
                    window.location.href =
                        "/learning";
                },
                700
            );
        }
    );
}
