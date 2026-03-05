import json
import numpy as np
from django.shortcuts import render
from django.http import JsonResponse
from django.utils.safestring import mark_safe
from sklearn.linear_model import LinearRegression

# Initialize model once
cpu_values = np.array([10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95])
temp_values = np.array([35,38,42,45,48,52,55,58,62,65,69,72,76,80,84,88,92,95])

model = LinearRegression()
model.fit(cpu_values.reshape(-1,1), temp_values)

slope = float(model.coef_[0])
intercept = float(model.intercept_)


def index(request):
    result = None
    usage = None
    
    if request.method == 'POST':
        try:
            usage = float(request.POST.get('usage', ''))
            pred = model.predict(np.array([[usage]]))[0]
            result = round(float(pred), 2)
        except (ValueError, TypeError):
            result = 'Invalid input'
    
    context = {
        'cpu_list': mark_safe(json.dumps(cpu_values.tolist())),
        'temp_list': mark_safe(json.dumps(temp_values.tolist())),
        'slope': slope,
        'intercept': intercept,
        'result': result,
        'usage': usage,
    }
    return render(request, 'index.html', context)


def predict_api(request):
    """API endpoint for predictions"""
    usage = request.GET.get('usage', type=float)
    
    if usage is None:
        return JsonResponse({'error': 'missing usage parameter'}, status=400)
    
    pred = model.predict(np.array([[usage]]))[0]
    return JsonResponse({
        'usage': usage,
        'predicted_temperature': float(pred)
    })
