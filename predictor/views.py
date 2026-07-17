import os
import joblib
import numpy as np
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.admin.views.decorators import staff_member_required
from django.conf import settings

from .forms import HousePredictionForm, DatasetUploadForm
from .models import PredictionHistory, Dataset

ML_DIR = os.path.join(settings.BASE_DIR, 'predictor', 'ml')
MODEL_PATH = os.path.join(ML_DIR, 'house_price_model.pkl')
SCALER_PATH = os.path.join(ML_DIR, 'scaler.pkl')
ENCODERS_PATH = os.path.join(ML_DIR, 'encoders.pkl')

_model = None
_scaler = None
_encoders_data = None


def _load_artifacts():
    """Loads model, scaler and encoders into memory (cached)."""
    global _model, _scaler, _encoders_data
    if _model is None:
        _model = joblib.load(MODEL_PATH)
    if _scaler is None:
        _scaler = joblib.load(SCALER_PATH)
    if _encoders_data is None:
        _encoders_data = joblib.load(ENCODERS_PATH)
    return _model, _scaler, _encoders_data


def home(request):
    return render(request, 'predictor/home.html')


def about(request):
    return render(request, 'predictor/about.html')


def predict_form(request):
    result = None
    if request.method == 'POST':
        form = HousePredictionForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            model, scaler, encoders_data = _load_artifacts()
            encoders = encoders_data['encoders']

            location_enc = encoders['location'].transform([data['location']])[0]
            furnishing_enc = encoders['furnishing'].transform([data['furnishing']])[0]

            features = np.array([[
                data['area'],
                data['bhk'],
                data['bathrooms'],
                data['floors'],
                int(data['parking']),
                data['house_age'],
                location_enc,
                furnishing_enc,
            ]])

            features_scaled = scaler.transform(features)
            predicted_price = model.predict(features_scaled)[0]
            predicted_price = max(round(float(predicted_price), 2), 0)

            history = PredictionHistory.objects.create(
                area=data['area'],
                bhk=data['bhk'],
                bathrooms=data['bathrooms'],
                floors=data['floors'],
                parking=bool(int(data['parking'])),
                house_age=data['house_age'],
                location=data['location'],
                furnishing=data['furnishing'],
                predicted_price=predicted_price,
            )
            return redirect('result', pk=history.pk)
    else:
        form = HousePredictionForm()

    return render(request, 'predictor/predict_form.html', {'form': form})


def result(request, pk):
    history = PredictionHistory.objects.filter(pk=pk).first()
    if not history:
        messages.error(request, 'Prediction not found.')
        return redirect('predict_form')
    return render(request, 'predictor/result.html', {'history': history})


def history_list(request):
    predictions = PredictionHistory.objects.all()[:100]
    return render(request, 'predictor/history.html', {'predictions': predictions})


def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')
        messages.error(request, 'Invalid credentials or insufficient permissions.')
    return render(request, 'predictor/admin_login.html')


def admin_logout(request):
    logout(request)
    return redirect('home')


@staff_member_required(login_url='admin_login')
def admin_dashboard(request):
    upload_form = DatasetUploadForm()
    if request.method == 'POST':
        upload_form = DatasetUploadForm(request.POST, request.FILES)
        if upload_form.is_valid():
            upload_form.save()
            messages.success(request, 'Dataset uploaded successfully. You can now retrain the model.')
            return redirect('admin_dashboard')

    datasets = Dataset.objects.all().order_by('-uploaded_at')
    predictions = PredictionHistory.objects.all()[:50]
    return render(request, 'predictor/admin_dashboard.html', {
        'upload_form': upload_form,
        'datasets': datasets,
        'predictions': predictions,
    })


@staff_member_required(login_url='admin_login')
def retrain_model(request):
    from .ml.train_model import train_and_save
    global _model, _scaler, _encoders_data
    try:
        train_and_save()
        _model = None
        _scaler = None
        _encoders_data = None
        messages.success(request, 'Model retrained successfully.')
    except Exception as e:
        messages.error(request, f'Retraining failed: {e}')
    return redirect('admin_dashboard')
