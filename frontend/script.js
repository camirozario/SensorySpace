async function loadOptions() {

    const response = await fetch("/options");

    const categories = await response.json();

    for (const [field, values] of Object.entries(categories)) {

        const select = document.getElementById(field);

        for (const value of values) {

            const option = document.createElement("option");

            option.value = value;
            option.textContent = value;

            select.appendChild(option);
        }
    }
}

loadOptions();

const temperatureInput = document.getElementById("ta");
const temperatureOutput = document.getElementById("ta-value");
const humidityInput = document.getElementById("rh");
const humidityOutput = document.getElementById("rh-value");

function bindRange(input, output, unit) {
    function update() {
        const min = Number(input.min);
        const progress = (input.valueAsNumber - min) / (Number(input.max) - min);
        input.style.setProperty("--range-fill", `${progress * 100}%`);
        output.value = `${input.value}${unit}`;
    }

    input.addEventListener("input", update);
    update();
}

bindRange(temperatureInput, temperatureOutput, " °C");
bindRange(humidityInput, humidityOutput, "%");


const THERMAL_RESULTS = {
    "-3": {
        label: "Muito frio",
        description: "O modelo estima uma sensação intensa de frio.",
        recommendation: "Avalie o aquecimento e a presença de correntes de ar frio."
    },
    "-2": {
        label: "Frio",
        description: "O ambiente apresenta tendência à sensação de frio.",
        recommendation: "Considere aumentar a temperatura interna ou ajustar a climatização."
    },
    "-1": {
        label: "Levemente frio",
        description: "O modelo estima uma sensação ligeiramente abaixo da neutralidade térmica.",
        recommendation: "Experimente pequenos ajustes na temperatura ou na circulação do ar."
    },
    "0": {
        label: "Neutro",
        description: "O modelo estima uma sensação térmica neutra.",
        recommendation: "Mantenha as condições atuais e observe a percepção dos ocupantes."
    },
    "1": {
        label: "Levemente quente",
        description: "O modelo estima uma sensação ligeiramente acima da neutralidade térmica.",
        recommendation: "Considere aumentar moderadamente a ventilação ou reduzir a temperatura."
    },
    "2": {
        label: "Quente",
        description: "O ambiente apresenta tendência à sensação de calor.",
        recommendation: "Avalie a climatização, a ventilação e a incidência solar."
    },
    "3": {
        label: "Muito quente",
        description: "O modelo estima uma sensação intensa de calor.",
        recommendation: "Investigue estratégias de resfriamento, sombreamento e renovação do ar."
    }
};

function showResult(sensation) {
    const thermalResult = THERMAL_RESULTS[sensation];
    document.getElementById("thermal-score").textContent = sensation;
    document.getElementById("thermal-sensation").textContent = thermalResult.label;
    document.getElementById("thermal-description").textContent = thermalResult.description;
    document.getElementById("thermal-recommendation").textContent = thermalResult.recommendation;
    document.getElementById("result-dialog").showModal();
}

const form = document.getElementById("prediction-form");

form.addEventListener("submit", async (event) => {

    event.preventDefault();

    // Coleta dos dados
    const formData = new FormData(form);
    const data = Object.fromEntries(formData.entries());

    // Conversão das variáveis numéricas
    const numericFields = ["ta", "rh", "vel", "clo", "met"];

    for (const field of numericFields) {
        data[field] = Number(data[field]);
    }

    // Requisição ao backend
    const response = await fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });

    // Interpretação da resposta
    const result = await response.json();

    if (!response.ok) {
        alert(result.error || "Não foi possível realizar a análise.");
        return;
    }

    showResult(result.thermal_sensation);
});

