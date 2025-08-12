def extract_quiz(page):
    questions = page.locator("#question-container .quiz-question")
    count = questions.count()
    all_qas = []
    for i in range(count):
        q_el = questions.nth(i)
        q_text = q_el.locator(".quiz-question-title p").first.inner_text().strip()
        choices = q_el.locator(".quiz-choice p")
        options = [choices.nth(j).inner_text().strip() for j in range(choices.count())]
        all_qas.append((q_el, q_text, options))
    return all_qas