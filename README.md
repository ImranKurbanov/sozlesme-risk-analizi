# Hukuki Sözleşme Risk Analizi Sistemi

Türkçe hukuki sözleşmelerdeki potansiyel riskli maddeleri **kural tabanlı (RegEx)** yaklaşımla tespit eden, önem derecesine göre sınıflandıran ve web arayüzü üzerinden raporlayan **LegalTech Karar Destek Sistemi** prototipi.

Bu proje, **İstanbul Ticaret Üniversitesi — Bilgisayar Mühendisliği Bölümü, Bilişim Hukuku (HUK319)** dersi kapsamında geliştirilmiştir.

---

## Temel Özellikler

- **Doğrudan Word (`.docx`) Yükleme:** Kullanıcılar sözleşme belgelerini metin kopyalamaya gerek kalmadan doğrudan arayüze yükleyebilir.
- **Bellek İçi (In-Memory) Güvenli İşleme:** Yüklenen `.docx` dosyaları sunucu diskine kaydedilmeden `io.BytesIO` üzerinden geçici bellekte (RAM) okunup analiz edilir. Bu sayede KVKK ve veri gizliliği ilkeleri doğrultusunda sunucuda kalıcı belge izi bırakılmaz.
- **Metin Yapıştırarak Hızlı Analiz:** Seçili sözleşme maddeleri doğrudan metin alanına yapıştırılarak anlık kontrol yapılabilir.
- **5 Temel Risk Kategorisi:**
  - **Cezai Şart / Yüksek Tazminat** (`Yüksek`)
  - **Tek Taraflı Fesih** (`Yüksek`)
  - **Uzun / Belirsiz Yükümlülük** (`Orta-Yüksek`)
  - **Gizlilik İhlali Sonucu** (`Orta-Yüksek`)
  - **Yetkili Mahkeme / Yetki** (`Orta`)
- **Türkçe Karakter Uyumluluğu:** Büyük/küçük `İ-i` ve `I-ı` dönüşüm hatalarını önleyen özel metin normalizasyonu içerir.
- **Etkileşimli API Dokümantasyonu:** FastAPI sayesinde `/docs` adresi üzerinden Swagger UI ile canlı test desteği sunar.

---

## Kullanılan Teknolojiler

| Katman | Teknolojiler |
| :--- | :--- |
| **Backend & API** | Python 3, FastAPI, Uvicorn, Pydantic |
| **Belge İşleme & NLP** | `python-docx`, `re` (RegEx), `python-multipart` |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript (Fetch API & FormData) |

---

## Proje Klasör Yapısı

```text
sozlesme-risk-analizi/
├── backend/
│   ├── main.py              # FastAPI sunucusu ve API uç noktaları (/analyze, /analyze-file)
│   ├── risk_engine.py       # Word okuma, cümle bölütleme ve RegEx risk analiz motoru
│   └── requirements.txt     # Python bağımlılık listesi
├── frontend/
│   ├── index.html           # Web arayüzü iskeleti
│   ├── style.css            # Arayüz stilleri ve risk öncelik kartları
│   └── script.js            # Backend bağlantısı ve dinamik sonuç oluşturma
├── .gitignore               # Önbellek ve hassas sözleşme dosyalarını (*.docx, *.pdf) hariç tutar
└── README.md
