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
```

---

## Kurulum ve Çalıştırma

### Ön Koşullar
- Bilgisayarınızda **Python 3.9 veya üzeri** kurulu olmalıdır.

### 1. Projeyi Bilgisayarınıza İndirin
```bash
git clone [https://github.com/ImranKurbanov/sozlesme-risk-analizi.git](https://github.com/ImranKurbanov/sozlesme-risk-analizi.git)
cd sozlesme-risk-analizi
```

### 2. Gerekli Python Paketlerini Kurun
```bash
cd backend
pip install -r requirements.txt
```

### 3. Backend (FastAPI) Sunucusunu Başlatın
```bash
python -m uvicorn main:app --reload
```
Terminalde `Application startup complete.` yazısını gördüğünüzde sunucu `http://127.0.0.1:8000` adresinde aktif olur. Etkileşimli API test ekranına `http://127.0.0.1:8000/docs` adresinden ulaşabilirsiniz. *(Arayüzü kullanırken bu terminali kapatmayın.)*

### 4. Web Arayüzünü Açın
Sunucu arka planda çalışırken `frontend/index.html` dosyasına çift tıklayarak tarayıcıda açın. Açılan ekrandan doğrudan `.docx` sözleşmesi yükleyebilir veya metin yapıştırarak analizi başlatabilirsiniz.

---

## API Uç Noktaları

| Metod | Uç Nokta | Açıklama |
| :--- | :--- | :--- |
| `GET` | `/` | Sunucunun aktif olduğunu doğrular. |
| `POST` | `/analyze` | JSON formatında gönderilen (`{"text": "..."}`) sözleşme metnini analiz eder. |
| `POST` | `/analyze-file` | `multipart/form-data` ile yüklenen `.docx` dosyasını bellekten okuyup analiz eder. |

---

## Veri Gizliliği ve Hukuki Uyarı

- **Veri Gizliliği (KVKK):** Gerçek veya örnek sözleşme belgeleri (`.docx`, `.pdf`, `.doc`) `.gitignore` kuralları ile versiyon kontrol sisteminin dışında tutulmuştur.
- **Sorumluluk Reddi:** Bu yazılım kesin hukuki görüş, mütalaa veya avukatlık hizmeti üretmez. Sistem yalnızca önceden tanımlanmış risk göstergelerini işaretleyen bir **karar destek prototipidir**. Nihai hukuki değerlendirme mutlaka yetkili bir hukuk uzmanı tarafından yapılmalıdır.

---

## Geliştirme Ekibi

- **Imran Kurbanov**
- **Sadık Ahmet Kara**
- **Umut Özyurt**