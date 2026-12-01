const TEXT_API_URL = "http://127.0.0.1:8000/analyze";
const FILE_API_URL = "http://127.0.0.1:8000/analyze-file";

const fileInput = document.getElementById("fileInput");
const uploadBtn = document.getElementById("uploadBtn");
const contractInput = document.getElementById("contractText");
const analyzeBtn = document.getElementById("analyzeBtn");
const sampleBtn = document.getElementById("sampleBtn");
const clearBtn = document.getElementById("clearBtn");
const errorMsg = document.getElementById("errorMsg");
const resultsSection = document.getElementById("resultsSection");
const resultsTitle = document.getElementById("resultsTitle");
const riskCountBadge = document.getElementById("riskCountBadge");
const riskList = document.getElementById("riskList");

sampleBtn.addEventListener("click", () => {
    contractInput.value =
        "Taraf, ihlal halinde 500.000 TL cezai şart öder.\n" +
        "Şirket sözleşmeyi herhangi bir bildirimde bulunmaksızın derhal feshedebilir.\n" +
        "Uyuşmazlıklarda İstanbul Mahkemeleri ve İcra Daireleri yetkilidir.\n" +
        "Taraflar sözleşmeyi karşılıklı mutabakatla sona erdirebilir.";
    errorMsg.classList.add("hidden");
});

clearBtn.addEventListener("click", () => {
    contractInput.value = "";
    fileInput.value = "";
    resultsSection.classList.add("hidden");
    errorMsg.classList.add("hidden");
});

// Word (.docx) dosyası ile analiz
uploadBtn.addEventListener("click", async () => {
    const file = fileInput.files[0];

    if (!file) {
        showError("Lütfen önce bilgisayarınızdan bir .docx dosyası seçin.");
        return;
    }

    errorMsg.classList.add("hidden");
    uploadBtn.disabled = true;
    uploadBtn.textContent = "Dosya Analiz Ediliyor...";

    const formData = new FormData();
    formData.append("file", file);

    try {
        const response = await fetch(FILE_API_URL, {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Dosya analiz edilirken bir hata oluştu.");
        }

        renderResults(data);
    } catch (err) {
        showError(err.message || "Backend sunucusuna bağlanılamadı.");
    } finally {
        uploadBtn.disabled = false;
        uploadBtn.textContent = "Dosyayı Analiz Et";
    }
});

// Yapıştırılan metin ile analiz
analyzeBtn.addEventListener("click", async () => {
    const text = contractInput.value.trim();

    if (!text) {
        showError("Lütfen analiz etmek için bir sözleşme metni girin.");
        return;
    }

    errorMsg.classList.add("hidden");
    analyzeBtn.disabled = true;
    analyzeBtn.textContent = "Analiz Ediliyor...";

    try {
        const response = await fetch(TEXT_API_URL, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text: text })
        });

        if (!response.ok) {
            throw new Error("Sunucudan geçersiz yanıt alındı.");
        }

        const data = await response.json();
        renderResults(data);
    } catch (err) {
        showError("Backend sunucusuna bağlanılamadı. Uvicorn sunucusunun açık olduğundan emin olun.");
    } finally {
        analyzeBtn.disabled = false;
        analyzeBtn.textContent = "Metni Analiz Et";
    }
});

function showError(message) {
    errorMsg.textContent = message;
    errorMsg.classList.remove("hidden");
}

function getSeverityClasses(severity) {
    if (severity === "Yüksek") {
        return { card: "severity-high", badge: "badge-high" };
    }
    if (severity === "Orta-Yüksek") {
        return { card: "severity-medium-high", badge: "badge-medium-high" };
    }
    return { card: "severity-medium", badge: "badge-medium" };
}

function renderResults(data) {
    riskList.innerHTML = "";
    resultsTitle.textContent = data.filename
        ? `Analiz Sonuçları — ${data.filename}`
        : "Analiz Sonuçları";
    riskCountBadge.textContent = `${data.risk_count} Risk Bulundu`;
    resultsSection.classList.remove("hidden");

    if (data.risk_count === 0) {
        const safeDiv = document.createElement("div");
        safeDiv.className = "no-risk";
        safeDiv.textContent = "Tanımlı kurallara göre belirgin bir risk ifadesi tespit edilmedi.";
        riskList.appendChild(safeDiv);
        return;
    }

    data.risks.forEach((risk) => {
        const classes = getSeverityClasses(risk.severity);

        const card = document.createElement("div");
        card.className = `risk-card ${classes.card}`;

        const header = document.createElement("div");
        header.className = "risk-header";

        const category = document.createElement("span");
        category.className = "risk-category";
        category.textContent = risk.category;

        const badge = document.createElement("span");
        badge.className = `risk-badge ${classes.badge}`;
        badge.textContent = `Öncelik: ${risk.severity}`;

        header.appendChild(category);
        header.appendChild(badge);

        const sentence = document.createElement("p");
        sentence.className = "risk-sentence";
        sentence.textContent = `"${risk.sentence}"`;

        const explanation = document.createElement("p");
        explanation.className = "risk-explanation";
        explanation.textContent = risk.explanation;

        card.appendChild(header);
        card.appendChild(sentence);
        card.appendChild(explanation);

        riskList.appendChild(card);
    });
}