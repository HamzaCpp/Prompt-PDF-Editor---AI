# utils.py

import os
from dotenv import load_dotenv
from google.generativeai import configure, GenerativeModel

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

def humanize_text(original_text):
    """
    Sends the text to Gemini for humanized rewriting and returns a short, usable result.
    """
    configure(api_key=API_KEY)
    model = GenerativeModel("gemini-1.5-flash")

    prompt = f"""Rewrite this to sound more natural, short and human-like for a heading. Return only the revised heading text, nothing else.

Original: {original_text}
"""

    response = model.generate_content(prompt)
    final_output = response.text.strip()

    # Keep only the first line (in case it's a multiline list)
    final_output = final_output.split("\n")[0]
    return final_output
