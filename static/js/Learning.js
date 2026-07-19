document.addEventListener("DOMContentLoaded", initializeLearningPage);

function initializeLearningPage() {
    const todayWord = document.getElementById("learning-today-word");
    const english = document.getElementById("learning-english");
    const quiz = document.getElementById("learning-quiz");
    const translation = document.getElementById("learning-translation");
    const resultMessage = document.getElementById("learning-result-message");
    const translationButton = document.getElementById("translation-button");
    const navigationButtons = document.getElementById("navigation-buttons");
    const replayButton = document.getElementById("replay-button");
    const backButton = document.getElementById("back-button");

    todayWord.textContent = sessionStorage.getItem("today_word") || "";
    english.textContent = sessionStorage.getItem("english") || "";
    quiz.textContent = sessionStorage.getItem("quiz") || "";
    translation.textContent = sessionStorage.getItem("translation") || "";

    showResultMessage(resultMessage);

    translationButton.addEventListener("click", () => {
        translation.hidden = false;
        translationButton.hidden = true;
        navigationButtons.hidden = false;
    });

    replayButton.addEventListener("click", () => {
        replayLearningData(replayButton, resultMessage);
    });

    backButton.addEventListener("click", () => {
        window.location.href = "/";
    });
}

function showResultMessage(element) {
    const status = Number(
        sessionStorage.getItem("learning_error_status")
    );
    const message = (
        sessionStorage.getItem("learning_result_message") || ""
    );

    element.textContent = message;
    element.classList.remove("success", "error");

    if (status === 0) {
        element.classList.add("success");
    } else if (status === 1 || status === 2) {
        element.classList.add("error");
    }
}

async function replayLearningData(button, resultMessage) {
    if (button.disabled) {
        return;
    }

    button.disabled = true;
    button.textContent = "Load";

    try {
        const response = await fetch("/api/create-learning-data", {
            method: "POST",
            headers: {"Content-Type": "application/json"}
        });
        const result = await response.json();
        const errorStatus = Number(result.error_status);
        const errorMessage = result.error_message || "";

        sessionStorage.setItem(
            "learning_error_status",
            String(errorStatus)
        );
        sessionStorage.setItem(
            "learning_result_message",
            errorMessage
        );

        if (errorStatus === 0 || errorStatus === 1) {
            saveLearningData(result);

            if (errorStatus === 1) {
                sessionStorage.setItem(
                    "learning_error_message",
                    errorMessage
                );
            } else {
                sessionStorage.removeItem("learning_error_message");
            }

            window.location.href = "/today-word";
            return;
        }

        showResultMessage(resultMessage);
    } catch (error) {
        sessionStorage.setItem("learning_error_status", "2");
        sessionStorage.setItem(
            "learning_result_message",
            `通信エラー：${error.message}`
        );
        showResultMessage(resultMessage);
    } finally {
        button.disabled = false;
        button.textContent = "Replay";
    }
}

function saveLearningData(result) {
    const learningData = result.learning_data || {};

    for (const key of [
        "today_word",
        "english",
        "quiz",
        "translation"
    ]) {
        sessionStorage.setItem(
            key,
            learningData[key] || result[key] || ""
        );
    }
}
