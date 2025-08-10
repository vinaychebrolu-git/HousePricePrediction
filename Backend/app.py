from flask import Flask, request, jsonify

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import joblib

from Config.DB import connect_db

from Models.UserModel import User

app = Flask(__name__)
connect_db()

df = pd.read_csv("data.csv")

x = df[["bedrooms", "bathrooms", "sqft_living", "sqft_lot", "floors", "waterfront", "view", "condition", "yr_built", "yr_renovated"]]
y = df["price"]

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size = 0.2, random_state = 42)

from xgboost import XGBRegressor

model = XGBRegressor()
model.fit(x_train, y_train)

joblib.dump(model, "model.pkl")

y_predict = model.predict(x_test)



@app.route('/', methods=['GET'])
def home():
    return "Welcome to the Home Page!"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    var1 = data["bedrooms"]
    var2 = data["bathrooms"]
    var3 = data["sqft_living"]
    var4 = data["sqft_lot"]
    var5 = data["floors"]
    var6 = data["waterfront"]
    var7 = data["view"]
    var8 = data["condition"]
    var9 = data["yr_built"]
    var10 = data["yr_renovated"]

    model1 = joblib.load("model.pkl")

    pred = model1.predict([[var1, var2, var3, var4, var5, var6, var7, var8, var9, var10]])[0]

    User(
        Name=data["name"],
        Email=data["email"],
        Bedrooms=var1,
        Bathrooms=var2,
        Sqft_Living=var3,
        Sqft_Lot=var4,
        Floors=var5,
        Waterfront=var6,
        View=var7,
        Condition=var8,
        Yr_Built=var9,
        Yr_Renovated=var10,
        Prediction=int(pred),
        Timestamp=pd.Timestamp.now()
    ).save()

    return jsonify({"Prediction": int(pred), "Name": data["name"], "Email": data["email"]})

app.run(debug=True)