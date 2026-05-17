
GEMINI_AVAILABLE = True

import json
import requests

from google import genai
from groq import Groq

from config.settings import (
    GOOGLE_API_KEY,
    GROQ_API_KEY,
    OLLAMA_MODEL
)

# ==========================
# GEMINI CLIENT
# ==========================

gemini_client = genai.Client(api_key=GOOGLE_API_KEY)

# ==========================
# GROQ CLIENT
# ==========================

groq_client = Groq(api_key=GROQ_API_KEY)


# ==========================
# GEMINI
# ==========================

def ask_gemini(prompt):

    response = gemini_client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )

    return response.text


# ==========================
# GROQ
# ==========================

def ask_groq(prompt):

    completion = groq_client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return completion.choices[0].message.content


# ==========================
# OLLAMA
# ==========================

def ask_ollama(prompt):

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        },
        timeout=60
    )

    return response.json()["response"]


# ==========================
# MASTER ROUTER
# ==========================

def ask_ai(prompt):

    global GEMINI_AVAILABLE

    # ==========================
    # TRY GEMINI
    # ==========================

    if GEMINI_AVAILABLE:

        try:

            print("\nUsing Gemini...")

            return ask_gemini(prompt)

        except Exception as e:

            print(f"\nGemini Failed: {e}")

            # Disable Gemini temporarily
            if "quota" in str(e).lower() or "429" in str(e):

                GEMINI_AVAILABLE = False

                print("\nGemini quota exhausted.")
                print("Switching to Groq only.")

    # ==========================
    # TRY GROQ
    # ==========================

    try:

        print("\nUsing Groq...")

        return ask_groq(prompt)

    except Exception as e:

        print(f"\nGroq Failed: {e}")

    # ==========================
    # TRY OLLAMA
    # ==========================

    try:

        print("\nUsing Ollama...")

        return ask_ollama(prompt)

    except Exception as e:

        print(f"\nOllama Failed: {e}")

    return None