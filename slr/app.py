from flask import Flask, render_template, request, jsonify
import numpy as np
from sklearn.linear_model import LinearRegression

app = Flask(__name__)

# Dataset (from your notebook)
cpu_values = np.array([10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95])
temp_values = np.array([35,38,42,45,48,52,55,58,62,65,69,72,76,80,84,88,92,95])

# Train model once at startup
model = LinearRegression()
model.fit(cpu_values.reshape(-1,1), temp_values)

slope = float(model.coef_[0])
intercept = float(model.intercept_)

@app.route('/', methods=['GET','POST'])
def index():
    result = None
    usage = None
    if request.method == 'POST':
        try:
            usage = float(request.form.get('usage', ''))
            pred = model.predict(np.array([[usage]]))[0]
            result = round(float(pred), 2)
        except Exception:
            result = 'Invalid input'
    return render_template(
        'index.html',
        cpu_list=cpu_values.tolist(),
        temp_list=temp_values.tolist(),
        slope=slope,
        intercept=intercept,
        result=result,
        usage=usage,
    )

@app.route('/predict')
def predict_api():
    usage = request.args.get('usage', type=float)
    if usage is None:
        return jsonify({'error': 'missing usage parameter'}), 400
    pred = model.predict(np.array([[usage]]))[0]
    return jsonify({'usage': usage, 'predicted_temperature': float(pred)})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
