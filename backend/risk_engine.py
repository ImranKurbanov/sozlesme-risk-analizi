import io
import docx
import re
import json

# Türkçe büyük İ ve I harflerini küçük harfe çevirirken hata olmaması için yardımcı fonksiyon
def turkce_kucult(metin):
    return metin.replace("İ", "i").replace("I", "ı").lower()

# Raporda belirlediğimiz 5 temel risk kategorisi ve RegEx kalıpları
RISK_KURALLARI = [
    {
        "category": "Cezai Şart / Yüksek Tazminat",
        "severity": "Yüksek",
        "patterns": [
            r"cezai\s+şart",
            r"ceza\s+koşulu",
            r"tazminat",
            r"\d[\d\.,]*\s*(tl|usd|eur|dolar|euro)\s*.*(ödemekle|öder|yükümlü)"
        ],
        "explanation": "Sözleşmede mali yükümlülük doğuran cezai şart veya tazminat ifadesi tespit edildi."
    },
    {
        "category": "Tek Taraflı Fesih",
        "severity": "Yüksek",
        "patterns": [
            r"tek\s+taraflı.*fesih",
            r"tek\s+taraflı.*feshedebilir",
            r"derhal\s+feshedebilir",
            r"bildirimsiz\s+fesih",
            r"bildirim.*olmaksızın.*fes",
            r"bildirime\s+gerek\s+kalmaksızın.*fes"
        ],
        "explanation": "Bir tarafa tek taraflı veya ön bildirimsiz sözleşmeyi sonlandırma yetkisi veriliyor."
    },
    {
        "category": "Yetkili Mahkeme / Yetki",
        "severity": "Orta",
        "patterns": [
            r"mahkemeleri\s+ve\s+icra\s+daireleri\s+yetkilidir",
            r"icra\s+daireleri\s+yetkilidir",
            r"mahkemeleri\s+yetkilidir"
        ],
        "explanation": "Uyuşmazlık durumunda yetkili kılınan yargı mercii hükmü içeriyor; aleyhe yetki kontrolü önerilir."
    },
    {
        "category": "Uzun / Belirsiz Yükümlülük",
        "severity": "Orta-Yüksek",
        "patterns": [
            r"süresiz",
            r"sınırsız\s+sorumluluk",
            r"gayrikabili\s+rücu",
            r"her\s+türlü\s+(zarar|tazminat|sorumluluk)"
        ],
        "explanation": "Sınırları net çizilmemiş, geniş veya süresiz yükümlülük ifadesi tespit edildi."
    },
    {
        "category": "Gizlilik İhlali Sonucu",
        "severity": "Orta-Yüksek",
        "patterns": [
            r"gizlilik.*ihlal",
            r"gizli\s+bilgi.*(ceza|tazminat|sorumlu)"
        ],
        "explanation": "Gizlilik yükümlülüğünün ihlaline bağlı yaptırım veya sorumluluk maddesi içeriyor."
    }
]

def sozlesme_oku(dosya_yolu):
    belge = docx.Document(dosya_yolu)
    okunan_metin = [p.text.strip() for p in belge.paragraphs if p.text.strip()]
    return "\n".join(okunan_metin)

def sozlesme_oku_bellekten(dosya_baytlari):
    # Dosyayı diske kaydetmeden doğrudan RAM üzerinden Word belgesi olarak açar
    belge = docx.Document(io.BytesIO(dosya_baytlari))
    okunan_metin = [p.text.strip() for p in belge.paragraphs if p.text.strip()]
    return "\n".join(okunan_metin)

def cumlelere_bol(metin):
    # Metni satır sonlarından ve nokta/soru/ünlem işaretlerinden cümlelere ayırır
    ham_cumleler = re.split(r'(?<=[.!?])\s+|\n+', metin)
    return [c.strip() for c in ham_cumleler if len(c.strip()) > 10]

def risk_analizi_yap(metin):
    cumleler = cumlelere_bol(metin)
    bulunan_riskler = []

    for cumle in cumleler:
        kucuk_cumle = turkce_kucult(cumle)

        for kural in RISK_KURALLARI:
            for kalip in kural["patterns"]:
                if re.search(kalip, kucuk_cumle):
                    bulunan_riskler.append({
                        "category": kural["category"],
                        "severity": kural["severity"],
                        "sentence": cumle,
                        "explanation": kural["explanation"]
                    })
                    break # Aynı kategoriyi aynı cümle için iki kez ekleme

    # Web arayüzüne ve FastAPI'ye dönecek standart veri paketi
    return {
        "contract_type": "Genel Ticari Sözleşme",
        "risk_count": len(bulunan_riskler),
        "risks": bulunan_riskler
    }

# Sadece bu dosyayı doğrudan çalıştırdığımızda test amaçlı çalışır
if __name__ == "__main__":
    sozlesme_metni = sozlesme_oku("test.docx")
    sonuc = risk_analizi_yap(sozlesme_metni)

    # Sonucu web'in göreceği JSON formatında güzelce ekrana basalım
    print(json.dumps(sonuc, ensure_ascii=False, indent=2))