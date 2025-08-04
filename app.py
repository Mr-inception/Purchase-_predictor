import numpy as np
import pandas as pd
from flask import Flask, request, jsonify, render_template_string
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import os

app = Flask(__name__)

# Load and train the model (same as your script)
df = pd.read_csv('ecommerce_data.csv')
X = df[['age', 'time_spent', 'added_to_cart']].values
y = df['purchase'].values
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LogisticRegression()
model.fit(X_train, y_train)

@app.route('/')
def home():
    # Read the HTML file and serve it
    with open('index.html', 'r') as file:
        html_content = file.read()
    return html_content

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    user_age = float(data['age'])
    user_time_spent = float(data['time_spent'])
    user_added_to_cart = int(data['added_to_cart'])
    user_data = np.array([[user_age, user_time_spent, user_added_to_cart]])
    prediction = model.predict(user_data)
    result = "Customer is likely to make a purchase." if prediction[0] == 1 else "Customer is not likely to make a purchase."
    return jsonify({'result': result})

if __name__ == '__main__':
    app.run(debug=True)