# E-commerce Purchase Prediction Web App

A machine learning web application that predicts whether a customer is likely to make a purchase based on their age, time spent on the website, and whether they added items to their cart.

## Features

- 🎯 Machine learning model using Logistic Regression
- 🌐 Web interface with modern UI
- 📊 Real-time predictions
- 📱 Responsive design

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python app.py
```

### 3. Access the Web App

Open your browser and go to: `http://localhost:5000`

## How to Use

1. Enter the customer's age
2. Enter the time spent on the website (in minutes)
3. Enter 1 if items were added to cart, 0 if not
4. Click "Predict Purchase Likelihood"
5. View the prediction result

## Project Structure

- `app.py` - Flask backend server
- `index.html` - Frontend web interface
- `e-commerce.py` - Original Python script
- `ecommerce_data.csv` - Training dataset
- `requirements.txt` - Python dependencies

## Technical Details

- **Backend**: Flask (Python)
- **Frontend**: HTML, CSS, JavaScript
- **Machine Learning**: Scikit-learn (Logistic Regression)
- **Data Processing**: Pandas, NumPy

## API Endpoints

- `GET /` - Serves the main web page
- `POST /predict` - Accepts customer data and returns prediction

### Example API Request

```json
{
  "age": 25,
  "time_spent": 15.5,
  "added_to_cart": 1
}
```

### Example API Response

```json
{
  "result": "Customer is likely to make a purchase."
}
``` 