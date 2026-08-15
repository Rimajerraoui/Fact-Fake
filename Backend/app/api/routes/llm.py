from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from app.models.models import FactCheck, VerdictEnum
from app.services.llm_service import generiere_fragen

router = APIRouter(prefix="/api/llm", tags=["LLM"])

@router.post("/generiere")
def generiere_und_speichere(anzahl: int = 5, thema: str = "Allgemeinwissen", db: Session = Depends(get_db)):
    fragen = generiere_fragen(anzahl, thema)
    gespeichert = []
    
    for f in fragen:
        verdict = VerdictEnum.TRUE if f["verdict"] == "true" else VerdictEnum.FALSE
        frage = FactCheck(
            claim=f["claim"],
            verdict=verdict,
            explanation=f["explanation"],
            source_url=""
        )
        db.add(frage)
        gespeichert.append(f["claim"])
    
    db.commit()
    return {"message": f"{len(gespeichert)} Fragen gespeichert!", "fragen": gespeichert}