from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from risk_engine import risk_analizi_yap, sozlesme_oku_bellekten

app = FastAPI(title="Hukuki Sözleşme Risk Analizi API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SozlesmeIstegi(BaseModel):
    text: str

@app.get("/")
def ana_sayfa():
    return {"mesaj": "Sözleşme Risk Analizi API aktif!"}

@app.post("/analyze")
def sozlesme_analiz_et(istek: SozlesmeIstegi):
    return risk_analizi_yap(istek.text)

@app.post("/analyze-file")
async def dosya_analiz_et(file: UploadFile = File(...)):
    # Sadece .docx uzantılı dosyaları kabul et
    if not file.filename.lower().endswith(".docx"):
        raise HTTPException(status_code=400, detail="Lütfen yalnızca .docx (Word) dosyası yükleyin.")

    try:
        icerik = await file.read()
        metin = sozlesme_oku_bellekten(icerik)
    except Exception:
        raise HTTPException(status_code=400, detail="Word dosyası okunamadı. Dosya bozuk veya şifreli olabilir.")

    if not metin.strip():
        raise HTTPException(status_code=400, detail="Yüklenen Word dosyasında okunabilir metin bulunamadı.")

    sonuc = risk_analizi_yap(metin)
    sonuc["filename"] = file.filename
    return sonuc