import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def get_answer(question, options):
    prompt = f"""
    Question: {question}
    Options: {', '.join(options)}
    Respond ONLY with the exact correct option text from the options.
    """
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content(prompt)
    return response.text.strip()
