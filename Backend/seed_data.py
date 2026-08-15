import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import SessionLocal, engine, Base
from app.models.models import FactCheck, VerdictEnum

Base.metadata.create_all(bind=engine)

def seed():
    db = SessionLocal()
    
    fragen = [
    {
        "claim": "Wissenschaftler bestätigen: Die Erde ist nur 6000 Jahre alt.",
        "verdict": VerdictEnum.FALSE,
        "explanation": "Die Erde ist ca. 4,5 Milliarden Jahre alt. Dies wurde durch Radiokarbondatierung bewiesen.",
        "source_url": "https://www.nasa.gov"
    },
    {
        "claim": "Wasser kocht bei normalem Luftdruck bei 100 Grad Celsius.",
        "verdict": VerdictEnum.TRUE,
        "explanation": "Das ist korrekt. Bei Normaldruck kocht Wasser bei exakt 100°C.",
        "source_url": "https://www.wissenschaft.de"
    },
    {
        "claim": "5G-Mobilfunk kann Viren übertragen und war die Ursache von COVID-19.",
        "verdict": VerdictEnum.FALSE,
        "explanation": "Viren sind biologisch und können nicht durch Funkwellen übertragen werden.",
        "source_url": "https://www.who.int"
    },
    {
        "claim": "Menschen und Schimpansen teilen etwa 98% ihrer DNA.",
        "verdict": VerdictEnum.TRUE,
        "explanation": "Korrekt! Genetische Studien zeigen 98-99% gemeinsame DNA.",
        "source_url": "https://www.genome.gov"
    },
    {
        "claim": "Studien beweisen, dass Impfungen bei Kindern Autismus verursachen.",
        "verdict": VerdictEnum.FALSE,
        "explanation": "Diese Behauptung basiert auf einer gefälschten Studie. Zahlreiche Studien widerlegen dies.",
        "source_url": "https://www.cdc.gov"
    },
]
    for frage in fragen:
        existiert = db.query(FactCheck).filter(FactCheck.claim == frage["claim"]).first()
        if not existiert:
            db.add(FactCheck(**frage))
    
    db.commit()
    db.close()
    print("✅ Seed-Daten erfolgreich eingefügt!")

if __name__ == "__main__":
    seed()