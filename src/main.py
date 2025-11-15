import random
from typing import List, Dict


Question = Dict[str, object]


def get_questions() -> List[Question]:
    """Возвращает список вопросов для викторины."""
    return [
        {
            "question": "Столица Франции?",
            "options": ["Берлин", "Париж", "Рим", "Мадрид"],
            "answer": 2,
        },
        {
            "question": "Какой тип данных в Python обозначает целое число?",
            "options": ["float", "str", "int", "bool"],
            "answer": 3,
        },
        {
            "question": "Какой оператор используется для возведения в степень в Python?",
            "options": ["^", "**", "//", "%%"],
            "answer": 2,
        },
        {
            "question": "Сколько байт занимает тип int в Python?",
            "options": [
                "Зависит от системы / теоретически неограничен",
                "4 байта",
                "8 байт",
                "2 байта",
            ],
            "answer": 1,
        },
        {
            "question": "Какой метод списка в Python добавляет элемент в конец?",
            "options": ["add()", "append()", "push()", "insert()"],
            "answer": 2,
        },
    ]


def ask_question(q: Question, index: int, total: int) -> bool:
    print(f"\nВопрос {index}/{total}")
    print(q["question"])
    for i, option in enumerate(q["options"], start=1):
        print(f"  {i}) {option}")

    while True:
        user_input = input("Ваш ответ (номер варианта, либо 'q' для выхода): ").strip()
        if user_input.lower() == "q":
            raise KeyboardInterrupt  # используем для аккуратного выхода
        if not user_input.isdigit():
            print("Введите, пожалуйста, номер варианта (1, 2, 3, ...).")
            continue
        choice = int(user_input)
        if not 1 <= choice <= len(q["options"]):
            print("Номер варианта вне диапазона. Попробуйте ещё раз.")
            continue
        break

    correct_index = q["answer"]
    if choice == correct_index:
        print("✅ Верно!")
        return True
    else:
        correct_text = q["options"][correct_index - 1]
        print(f"❌ Неверно. Правильный ответ: {correct_text}")
        return False


def run_quiz():
    print("Добро пожаловать в консольную викторину по общим знаниям!\n")
    questions = get_questions()
    random.shuffle(questions)

    total = len(questions)
    correct = 0

    try:
        for i, q in enumerate(questions, start=1):
            if ask_question(q, i, total):
                correct += 1
    except KeyboardInterrupt:
        print("\nВы вышли из викторины.")
    finally:
        if total > 0:
            print("\nИтоги викторины:")
            print(f"Правильных ответов: {correct} из {total}")
            if total:
                score = correct / total * 100
                print(f"Процент правильных ответов: {score:.1f}%")


if __name__ == "__main__":
    run_quiz()
