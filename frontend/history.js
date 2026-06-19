function loadHistory() {

    const history =
        JSON.parse(localStorage.getItem("scanHistory"))
        || [];

    const container =
        document.getElementById("historyContainer");

    // ===== STATS START =====

    const total = history.length;

    const phishing = history.filter(
        item => item.prediction === "Phishing"
    ).length;

    const safe = history.filter(
        item => item.prediction === "Legitimate"
    ).length;

    const highRisk = history.filter(
        item => item.risk === "High"
    ).length;

    const lowRisk = history.filter(
        item => item.risk === "Low"
    ).length;

    const mediumRisk = history.filter(
       item => item.risk === "Medium"
    ).length;

    createCharts(
        safe,
        phishing,
        lowRisk,
        mediumRisk,
        highRisk
    );

    const avgConfidence =
        total > 0
        ? Math.round(
            history.reduce(
                (sum, item) =>
                    sum + Number(item.confidence),
                0
            ) / total
        )
        : 0;

    document.getElementById("totalScans").innerText =
        total;

    document.getElementById("safeSites").innerText =
        safe;

    document.getElementById("phishingSites").innerText =
        phishing;

    document.getElementById("avgConfidence").innerText =
        avgConfidence + "%";

    document.getElementById("highRisk").innerText =
        highRisk;

    // ===== STATS END =====

    if(history.length === 0){

        container.innerHTML =
            "<p>No scans yet.</p>";

        return;
    }

    let html = "";

    history.forEach(item => {

        html += `
        <div class="history-card">

            <h3>${item.url}</h3>

            <p><strong>Prediction:</strong> ${item.prediction}</p>

            <p><strong>Confidence:</strong> ${item.confidence}%</p>

            <p><strong>Risk:</strong> ${item.risk}</p>

            <p><strong>Time:</strong> ${item.time}</p>

        </div>
        `;
    });

    container.innerHTML = html;
}

function createCharts(
    safe,
    phishing,
    lowRisk,
    mediumRisk,
    highRisk
){

    new Chart(
        document.getElementById("predictionChart"),
        {
            type: "pie",
            data: {
                labels: [
                    "Legitimate",
                    "Phishing"
                ],
                datasets: [{
                    data: [
                        safe,
                        phishing
                    ]
                }]
            }
        }
    );

    new Chart(
        document.getElementById("riskChart"),
        {
            type: "bar",
            data: {
                labels: [
                    "Low",
                    "Medium",
                    "High"
                ],
                datasets: [{
                    label: "Risk Level",
                    data: [
                        lowRisk,
                        mediumRisk,
                        highRisk
                    ]
                }]
            }
        }
    );
}
function clearHistory(){

    localStorage.removeItem("scanHistory");

    loadHistory();
}

loadHistory();