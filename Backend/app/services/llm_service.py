import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

def generiere_fragen(anzahl: int = 5, thema: str = "Allgemeinwissen") -> list:
    prompt = f"""Erstelle {anzahl} Fakt-oder-Fake Fragen auf Deutsch zum Thema "{thema}".
    
Antworte NUR mit einem JSON Array in diesem Format:
[
  {{
    "claim": "Die Aussage die bewertet werden soll",
    "verdict": "true" oder "false",
    "explanation": "Kurze Erklärung warum es wahr oder falsch ist"
  }}
]

Keine weiteren Texte, nur das JSON Array!"""

    response = model.generate_content(prompt)
    text = response.text.strip()
    
    if text.startswith("```"):
        text = text.split("```")[1]
        if text.startswith("json"):
            text = text[4:]
    
    return json.loads(text.strip())