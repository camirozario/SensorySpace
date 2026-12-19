from flask import Flask, jsonify, request
from services.prediction_service import predict_thermal_sensation

app=Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "SensorySpace API",
        "status": "online"
    })

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    print("Dados recebidos:", data)
    print("Tipo dos dados:", type(data))

    prediction = predict_thermal_sensation(data)

    return jsonify({
        "thermal_sensation": prediction
    }), 200

if __name__=="__main__":
    app.run(debug=True,port=5000)
