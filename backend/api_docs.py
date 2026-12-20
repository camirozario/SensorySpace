from services.prediction_service import ALLOWED_CATEGORIES
from validators.prediction_validator import NUMERIC_RANGES, REQUIRED_FIELDS


FIELD_DESCRIPTIONS = {
    "ta": "Temperatura do ar (°C).",
    "rh": "Umidade relativa do ar (%).",
    "vel": "Velocidade do ar (m/s).",
    "clo": "Isolamento térmico da vestimenta (clo).",
    "met": "Taxa metabólica (met).",
    "building_type": "Tipo de edificação.",
    "cooling_type": "Tipo de resfriamento.",
    "season": "Estação do ano.",
    "climate": "Classificação do clima.",
}


def object_schema(properties):
    return {"type": "object", "properties": properties, "required": list(properties)}


def json_content(schema):
    return {"application/json": {"schema": {"$ref": f"#/components/schemas/{schema}"}}}


def build_openapi_spec():
    fields = {
        name: {
            "type": "number",
            "description": FIELD_DESCRIPTIONS[name],
            "minimum": low,
            "maximum": high,
        }
        for name, (low, high) in NUMERIC_RANGES.items()
    }
    options = {}
    for name, values in ALLOWED_CATEGORIES.items():
        fields[name] = {"type": "string", "description": FIELD_DESCRIPTIONS[name], "enum": values}
        options[name] = {"type": "array", "items": fields[name]}

    return {
        "openapi": "3.0.3",
        "info": {
            "title": "SensorySpace API",
            "version": "1.0.0",
            "description": "Estime a sensação térmica a partir de dados ambientais, pessoais e da edificação.",
        },
        "paths": {
            "/": {"get": {
                "summary": "Consultar o estado da API",
                "responses": {"200": {"description": "API online.", "content": json_content("Status")}},
            }},
            "/options": {"get": {
                "summary": "Listar as categorias aceitas pelo modelo",
                "description": "Use os valores retornados nos campos de texto de POST /predict.",
                "responses": {"200": {"description": "Categorias por campo.", "content": json_content("Options")}},
            }},
            "/predict": {"post": {
                "summary": "Estimar a sensação térmica",
                "requestBody": {"required": True, "content": json_content("PredictionInput")},
                "responses": {
                    "200": {"description": "Classe prevista pelo modelo.", "content": json_content("Prediction")},
                    "400": {
                        "description": "Corpo JSON inválido, campo ausente ou valor fora das opções permitidas.",
                        "content": json_content("Error"),
                    },
                },
            }},
        },
        "components": {"schemas": {
            "Status": object_schema({
                "message": {"type": "string", "example": "SensorySpace API"},
                "status": {"type": "string", "example": "online"},
            }),
            "Options": object_schema(options),
            "PredictionInput": {
                "type": "object",
                "required": REQUIRED_FIELDS,
                "properties": fields,
                "example": {
                    "ta": 23.3, "rh": 40.5, "vel": 0.07, "clo": 0.59, "met": 1.0,
                    "building_type": "office", "cooling_type": "air conditioned",
                    "season": "winter", "climate": "humid midlatitude",
                },
            },
            "Prediction": object_schema({"thermal_sensation": {"type": "integer", "example": 0}}),
            "Error": object_schema({"error": {"type": "string", "example": "Campo obrigatório ausente: ta"}}),
        }},
    }
