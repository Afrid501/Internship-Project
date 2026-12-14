app = Flask(__name__)

# Load trained pipeline
model = joblib.load("heart_disease_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = {
            "Gender": request.form["Gender"],
            "age": float(request.form["age"]),
            "education": request.form["education"],
            "currentSmoker": int(request.form["currentSmoker"]),
            "cigsPerDay": float(request.form["cigsPerDay"]),
            "BPMeds": int(request.form["BPMeds"]),
            "prevalentStroke": request.form["prevalentStroke"],
            "prevalentHyp": int(request.form["prevalentHyp"]),
            "diabetes": int(request.form["diabetes"]),
            "totChol": float(request.form["totChol"]),
            "sysBP": float(request.form["sysBP"]),
            "diaBP": float(request.form["diaBP"]),
            "BMI": float(request.form["BMI"]),
            "heartRate": float(request.form["heartRate"]),
            "glucose": float(request.form["glucose"])
        }

        input_data = pd.DataFrame([data])

        prediction = model.predict(input_data)[0]

        if prediction == 1:
            result = "Higher predicted heart disease risk"
        else:
            result = "Lower predicted heart disease risk"

        return render_template("index.html", prediction=result)

    except Exception as e:
        return render_template("index.html", prediction=f"Error: {str(e)}")


if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)
