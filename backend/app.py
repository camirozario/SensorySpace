from flask import Flask, jsonify, render_template, request, send_from_directory
from api_docs import build_openapi_spec
from services.prediction_service import (
    predict_thermal_sensation,
    ALLOWED_CATEGORIES)
from validators.prediction_validator import validate_prediction_data

app = Flask(
    __name__,
    static_folder="../frontend",
    static_url_path="/static"
)

@app.route("/app", methods=["GET"])
def frontend():
    return send_from_directory(
        app.static_folder,
        "index.html"
    )

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "SensorySpace API",
        "status": "online"
    })

@app.get("/docs", strict_slashes=False)
def swagger_ui():
    return render_template("swagger.html")


@app.get("/openapi.json")
def openapi():
    return jsonify(build_openapi_spec())


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Os dados devem ser enviados como um objeto JSON."
        }), 400

    try:
        validate_prediction_data(data)

    except ValueError as error:
        return jsonify({
            "error": str(error)
        }), 400

    prediction = predict_thermal_sensation(data)

    return jsonify({
        "thermal_sensation": prediction
    }), 200

@app.route("/options", methods=["GET"])
def get_options():
    return jsonify(ALLOWED_CATEGORIES), 200

if __name__=="__main__":
    app.run(debug=True,port=5000)
