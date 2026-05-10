from flask import Flask, render_template, request, redirect, url_for, session
import torch
import pandas as pd
import joblib
from model import QRNN

app = Flask(__name__)
app.secret_key = "secret123"

# Load model
model = QRNN(4)
model.load_state_dict(torch.load("model.pth", map_location="cpu"))
model.eval()

scaler = joblib.load("scaler.pkl")

# -----------------------------
# Routes
# -----------------------------
@app.route("/")
def landing():
    return render_template("landing.html")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "1234":
            session["user"] = username
            return redirect("/home")
        else:
            return "Invalid Credentials"

    return render_template("login.html")

@app.route("/home")
def home():
    if "user" not in session:
        return redirect("/login")
    return render_template("index.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")

@app.route("/predict", methods=["POST"])
def predict():

    utr = request.form["utr"]
    amount = float(request.form["amount"])
    platform = request.form["platform"]
    time_input = request.form["time"]
    date = request.form["date"]

    hour = pd.to_datetime(time_input).hour
    is_night = 1 if hour < 6 or hour > 22 else 0
    platform_risk = 1 if platform == "BankTransfer" else 0

    input_df = pd.DataFrame([[amount,hour,is_night,platform_risk]],
                            columns=['amount','hour','is_night','platform_risk'])

    input_scaled = scaler.transform(input_df)
    tensor = torch.tensor(input_scaled, dtype=torch.float32)

    with torch.no_grad():
        prob = model(tensor).item()

    if prob > 0.5:
        result = "Fraud"
    elif prob > 0.3:
        result = "Suspicious"
    else:
        result = "Normal"

    return render_template("result.html",
                           utr=utr,
                           platform=platform,
                           amount=amount,
                           date=date,
                           time=time_input,
                           prob=round(prob,4),
                           result=result)

if __name__ == "__main__":
    app.run(debug=True)