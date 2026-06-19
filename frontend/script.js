console.log("History JS Loaded");
async function scanURL() {

    const url = document.getElementById("urlInput").value;

    const resultDiv = document.getElementById("result");

    resultDiv.innerHTML = "Scanning...";

    try {

        const response = await fetch(
            "https://ai-phishing-detector-yrjz.onrender.com/scan",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    url: url
                })
            }
        );

        const data = await response.json();
        let history = JSON.parse(localStorage.getItem("scanHistory")) || [];

        history.unshift({
            url: data.url,
            prediction: data.prediction,
            confidence: data.confidence,
            risk: data.risk_level,
            time: new Date().toLocaleString()
        });

        localStorage.setItem(
            "scanHistory",
            JSON.stringify(history)
        );

        const sslStatus = data.ssl_valid ? "✅ Yes" : "❌ No";

        let riskDisplay = data.risk_level;

        if (data.risk_level === "Low")
            riskDisplay = "🟢 Low";

        else if (data.risk_level === "Medium")
            riskDisplay = "🟡 Medium";

        else if (data.risk_level === "High")
            riskDisplay = "🔴 High";

        const cardClass =
            data.prediction === "Phishing"
            ? "result-phishing"
            : "result-safe";

        const resultTitle =
            data.prediction === "Phishing"
            ? "🔴 PHISHING DETECTED"
            : "🟢 WEBSITE APPEARS SAFE";

        resultDiv.innerHTML = `

        <div class="result-card ${cardClass}">

            <div class="result-title">
                ${resultTitle}
            </div>

            <div class="result-grid">

                <div class="info-box">

                    <h3>🌐 Website Details</h3>

                    <p><strong>URL:</strong> ${data.url}</p>

                    <p><strong>🎯 Prediction:</strong>
                    ${data.prediction}</p>

                    <p><strong>📈 Confidence:</strong>
                    ${data.confidence}%</p>

                </div>

            <div class="info-box">

                <h3>🔒 Security Analysis</h3>

                <p><strong>⚠ Risk Level:</strong>
                ${riskDisplay}</p>

                <p><strong>📅 Domain Age:</strong>
                ${data.domain_age_days} days</p>

                <p><strong>🛡 SSL Valid:</strong>
                ${sslStatus}</p>

                <p><strong>🏢 SSL Issuer:</strong>
                ${data.ssl_issuer}</p>

            </div>

            <div class="info-box">

                <h3>🤖 AI Explanation</h3>

                <p>${data.explanation}</p>

            </div>

        </div>

        `;

    }
    catch(error){

        resultDiv.innerHTML =
        "Error connecting to backend";

        console.error(error);
    }
}
