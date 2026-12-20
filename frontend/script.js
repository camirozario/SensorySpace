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

//Atualização Dinâmica dos Sliders

const temperatureInput = document.getElementById("ta");
const temperatureOutput = document.getElementById("ta-value");

temperatureInput.addEventListener("input", () => {
    temperatureOutput.value = `${temperatureInput.value} °C`;
});


const humidityInput = document.getElementById("rh");
const humidityOutput = document.getElementById("rh-value");

humidityInput.addEventListener("input", () => {
    humidityOutput.value = `${humidityInput.value}%`;
});


//enviar dados ao backend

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

    console.log(result);
});

