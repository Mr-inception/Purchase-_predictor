import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# Read data from CSV file
df = pd.read_csv('ecommerce_data.csv')

# Extract features (X) and target (y) from the dataframe
X = df[['age', 'time_spent', 'added_to_cart']].values
y = df['purchase'].values

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create and train the model
model = LogisticRegression()
model.fit(X_train, y_train)

# Calculate and print model accuracy
accuracy = model.score(X_test, y_test)
print(f"Model Accuracy: {accuracy:.2f}")

# Get user input for prediction
user_age = float(input("Enter Customer age: "))
user_time_spent = float(input("Enter Time spent on website: "))
user_added_to_cart = int(input("Enter 1 if added to cart, else enter 0: "))

# Make prediction
user_data = np.array([[user_age, user_time_spent, user_added_to_cart]])
prediction = model.predict(user_data)

# Display prediction result
if prediction[0] == 1:
    print("Customer is likely to make a purchase.")
else:
    print("Customer is not likely to make a purchase.")