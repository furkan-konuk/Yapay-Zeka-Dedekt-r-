document.addEventListener('DOMContentLoaded', () => {
    const analyzeBtn = document.getElementById('analyze-btn');
    const textInput = document.getElementById('text-input');
    const resultSection = document.getElementById('result-section');
    const resultLabel = document.getElementById('result-label');
    const confidenceBar = document.getElementById('confidence-bar');
    const confidenceText = document.getElementById('confidence-text');
    const errorMessage = document.getElementById('error-message');
    const btnText = document.querySelector('.btn-text');
    const spinner = document.querySelector('.spinner');

    analyzeBtn.addEventListener('click', async () => {
        const text = textInput.value.trim();

        if (!text) {
            showError("Lütfen analiz etmek için bir metin girin.");
            return;
        }

        // UI'ı Yükleniyor durumuna geçir
        hideError();
        resultSection.classList.add('hidden');
        analyzeBtn.disabled = true;
        btnText.classList.add('hidden');
        spinner.classList.remove('hidden');

        try {
            const response = await fetch('/analiz', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ text: text })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || "Bir hata oluştu.");
            }

            showResult(data.sonuc, data.guven);

        } catch (error) {
            showError(error.message);
        } finally {
            // UI'ı normal duruma döndür
            analyzeBtn.disabled = false;
            btnText.classList.remove('hidden');
            spinner.classList.add('hidden');
        }
    });

    function showResult(sonuc, guven) {
        resultSection.classList.remove('hidden');
        
        resultLabel.textContent = sonuc;
        
        // Renklendirme
        if (sonuc === "Yapay Zeka") {
            resultLabel.className = "label-ai";
            confidenceBar.style.background = "linear-gradient(90deg, #f43f5e, #ec4899)";
        } else {
            resultLabel.className = "label-human";
            confidenceBar.style.background = "linear-gradient(90deg, #10b981, #34d399)";
        }

        // Animasyon için önce 0 yapıp sonra değere çekiyoruz
        confidenceBar.style.width = "0%";
        setTimeout(() => {
            confidenceBar.style.width = `${guven}%`;
        }, 50);

        confidenceText.textContent = `Güven Oranı: %${guven}`;
    }

    function showError(message) {
        errorMessage.textContent = message;
        errorMessage.classList.remove('hidden');
        setTimeout(() => {
            errorMessage.classList.add('hidden');
        }, 4000);
    }

    function hideError() {
        errorMessage.classList.add('hidden');
    }
});
