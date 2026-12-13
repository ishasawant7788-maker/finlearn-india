from core.loader import load_lesson


def test_load_lesson():

    metadata, content = load_lesson(
        "content/foundations/inflation.md"
    )

    assert metadata["id"] == "lesson-inflation"

    assert metadata["title"] == "Inflation and Purchasing Power"

    assert content != ""
from core.quiz_loader import load_quiz


def test_load_quiz():

    quiz = load_quiz("quizzes/inflation_quiz.yaml")

    assert quiz["quiz_id"] == "quiz-inflation"

    assert quiz["title"] == "Inflation and Purchasing Power"

    assert len(quiz["questions"]) == 5    

