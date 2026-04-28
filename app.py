from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# load model
model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    experience = float(request.form['experience'])
    
    # model expects 2D input
    prediction = model.predict([[experience]])
    
    return render_template('index.html', 
                           prediction_text=f"Predicted Salary: {prediction[0]:.2f}")

if __name__ == "__main__":
    app.run(debug=True)