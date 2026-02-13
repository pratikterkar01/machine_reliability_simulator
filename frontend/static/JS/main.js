const BASE_URL = "http://127.0.0.1:8000/api/reliability";
const WEIBULL_ENDPOINT = "/weibull";

let chart;

async function calculate() {
    const time = parseFloat(document.getElementById("time").value);
    const shape = parseFloat(document.getElementById("shape").value);
    const scale = parseFloat(document.getElementById("scale").value);

    if (!time || !shape || !scale) {
        alert("Enter all values");
        return;
    }

    const url = `${BASE_URL}${WEIBULL_ENDPOINT}?time=${time}&shape=${shape}&scale=${scale}`;
    console.log("Calling:", url);

    const res = await fetch(url);
    const data = await res.json();

    document.getElementById("result").innerText =
        `Reliability = ${data.reliability.toFixed(6)}`;

    plotCurve(shape, scale);
}

function plotCurve(beta, eta) {
    let t = [];
    let R = [];

    for (let i = 0; i <= 50; i++) {
        t.push(i);
        R.push(Math.exp(-Math.pow(i/eta, beta)));
    }

    if (chart) chart.destroy();

    const ctx = document.getElementById("reliabilityChart").getContext("2d");
    chart = new Chart(ctx, {
        type: "line",
        data: {
            labels: t,
            datasets: [{
                label: "Weibull Reliability Curve",
                data: R,
                borderColor: "#22d3ee",
                tension: 0.4,
                fill: false
            }]
        }
    });
}
