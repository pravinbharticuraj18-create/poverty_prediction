from flask import Flask, request, render_template_string
import pickle
import os

app = Flask(__name__)

# Load model safely
model_path = os.path.join(os.path.dirname(__file__), "poverty_model.pkl")
model = pickle.load(open(model_path, "rb"))

# Simple HTML (no external template needed)
html_form = """
<h2>Poverty Prediction</h2>
<form action="/predict" method="post">
    Population Change: <input type="text" name="POP_CHNG"><br><br>
    Employment: <input type="text" name="N_EMPLD"><br><br>
    Tax Rate: <input type="text" name="TAX_RATE"><br><br>
    Phone Access: <input type="text" name="PT_PHONE"><br><br>
    Rural %: <input type="text" name="PT_RURAL"><br><br>
    Age: <input type="text" name="AGE"><br><br>
    <input type="submit" value="Predict">
</form>
"""

@app.route('/')
def home():
    return render_template_string(html_form)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        pop = float(request.form['POP_CHNG'])
        emp = float(request.form['N_EMPLD'])
        tax = float(request.form['TAX_RATE'])
        phone = float(request.form['PT_PHONE'])
        rural = float(request.form['PT_RURAL'])
        age = float(request.form['AGE'])

        prediction = model.predict([[pop, emp, tax, phone, rural, age]])

        return f"<h3>Predicted PT_POOR: {prediction[0]:.2f}</h3><br><a href='/'>Go Back</a>"

    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    app.run(debug=True)
