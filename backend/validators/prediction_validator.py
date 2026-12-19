from services.prediction_service import ALLOWED_CATEGORIES

REQUIRED_FIELDS = [
    "ta",
    "rh",
    "vel",
    "clo",
    "met",
    "building_type",
    "cooling_type",
    "season",
    "climate"
]

NUMERIC_RANGES = {
    "ta": (10, 40),
    "rh": (0, 100),
    "vel": (0, 4),
    "clo": (0, 4),
    "met": (0.65, 4)
}


def validate_prediction_data(data):

    for field in REQUIRED_FIELDS:

        if field not in data:
            raise ValueError(f"Campo obrigatório ausente: {field}")


    for field, (minimum, maximum) in NUMERIC_RANGES.items():

        value = data[field]

        if type(value) not in (int,float):
            raise ValueError (f"O campo {field} deve ser numérico.")

        if not minimum <= value <= maximum:
            raise ValueError (f"O campo {field} deve estar entre {minimum} e {maximum}")

    for field, categories in ALLOWED_CATEGORIES.items():

        if data[field] not in categories:
            raise ValueError(
                f"Categoria inválida para o campo {field}."
            )