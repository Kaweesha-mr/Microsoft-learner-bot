import os

from playwright.sync_api import sync_playwright
import sys
import time
from quiz_parser import extract_quiz
from gemini_client import get_answer

COURSE_URL = os.getenv("PATH_TO_COURSE_URL", "https://example.com/course")

def is_quiz_fully_answered(page):
    questions = page.locator("#question-container .quiz-question")
    count = questions.count()
    for i in range(count):
        q_el = questions.nth(i)
        checked_inputs = q_el.locator("input[type='radio']:checked")
        if checked_inputs.count() == 0:
            return False  # Found unanswered question
    return True  # All questions answered

def main():
    with sync_playwright() as p:
        user_data_dir = "playwright_profile"
        browser = p.chromium.launch_persistent_context(user_data_dir, headless=False)
        page = browser.new_page()
        page.goto(COURSE_URL)

        print("[INFO] If not logged in, please log in now.")
        input("[INFO] Press ENTER when ready...")

        all_questions_answered = False

        while True:
            try:
                quiz_container = page.locator("#question-container")

                if quiz_container.is_visible():
                    all_questions_answered = is_quiz_fully_answered(page)

                    if not all_questions_answered:
                        print("[INFO] Quiz detected and not answered. Extracting questions...")
                        qas = extract_quiz(page)
                        for q_el, question, options in qas:
                            print(f"Q: {question}")
                            print(f"Options: {options}")
                            answer = get_answer(question, options)
                            print(f"Gemini answered: {answer}")

                            found = False
                            for option_text in options:
                                if answer.lower() in option_text.lower():
                                    choice_selector = f"label:has-text('{option_text}') input[type='radio']"
                                    q_el.locator(choice_selector).click()
                                    print(f"[INFO] Clicked answer: {option_text}")
                                    found = True
                                    break
                            if not found:
                                print("[WARN] Gemini's answer did not match any option. Skipping click.")

                        submit_btn = page.locator("button:has-text('Submit answers')")
                        if submit_btn.is_visible():
                            submit_btn.click()
                            print("[INFO] Submitted quiz answers.")
                            time.sleep(3)
                            all_questions_answered = True
                        else:
                            print("[WARN] Submit button not found after quiz.")
                        time.sleep(2)
                        continue  # after answering quiz, check page again next loop

                    else:
                        print("[INFO] Quiz already answered. Proceeding to navigation buttons...")

                # Navigation buttons with smart wait
                nav_buttons = [
                    ("#start-unit", "[INFO] Clicked Start"),
                    ("span:has-text('Continue')", "[INFO] Clicked Continue"),
                    ("span:has-text('Check your answers')", "[INFO] Clicked Check your answers"),
                    ("span:has-text('Complete module')", "[INFO] Clicked Complete module"),
                    ("span:has-text('Next')", "[INFO] Clicked Next"),
                    ("span:has-text('Submit')", "[INFO] Clicked Submit"),
                    ("span:has-text('Complete module')", "[INFO] Clicked Complete module"),
                ]

                clicked = False
                for selector, log_msg in nav_buttons:
                    btn = page.locator(selector)
                    try:
                        btn.wait_for(state="visible", timeout=2000)
                        btn.click()
                        print(log_msg)
                        time.sleep(2)
                        clicked = True
                        all_questions_answered = False  # reset for next page
                        break
                    except:
                        # Button not visible in time, try next
                        continue

                if not clicked:
                    print("[INFO] No navigation buttons found, assuming end of module.")
                    break

            except Exception as e:
                print(f"[ERROR] Exception caught: {e}")
                break

        print("[INFO] Automation finished. Closing browser.")
        browser.close()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        COURSE_URL = sys.argv[1]
    main()
