
# Microsoft Learn Quiz Automation Bot

This Python app automates answering quizzes on Microsoft Learn using Playwright for browser automation and Gemini AI for question answering.

## Features

- Extracts quiz questions and options from Microsoft Learn modules
- Uses Gemini AI to select the correct answer
- Automatically submits answers and navigates through course modules

## Requirements

- Python 3.11+
- [pip](https://pip.pypa.io/en/stable/)
- [Playwright](https://playwright.dev/python/)
- Google Gemini API key

## Setup

1. **Clone the repository:**
   ```sh
   git clone <your-repo-url>
   cd <your-repo-directory>
   ```

2. **Create a virtual environment:**
   ```sh
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```sh
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers:**
   ```sh
   python -m playwright install --with-deps
   ```

5. **Set up environment variables:**

   Create a `.env` file in the project root with the following content:
   ```
   GEMINI_API_KEY=your_gemini_api_key_here
   PATH_TO_COURSE_URL="https://learn.microsoft.com/en-us/training/modules/power-bi-copilot/"
   ```

   Replace `your_gemini_api_key_here` with your actual Gemini API key.
   You can change the `PATH_TO_COURSE_URL` to any Microsoft Learn module URL.

## Usage

1. **Run the bot:**
   ```sh
   python bot.py
   ```

   Or to specify a different course URL:
   ```sh
   python bot.py "https://learn.microsoft.com/en-us/training/modules/your-module/"
   ```

2. **Login:**
   - The browser will open. Log in to your Microsoft account if prompted.
   - Press ENTER in the terminal after logging in.

3. **Automation:**
   - The bot will detect quizzes, answer them using Gemini, and navigate through the module automatically.

## Notes

- This tool is for educational and research purposes only.
- Ensure compliance with Microsoft Learn's terms of service.
