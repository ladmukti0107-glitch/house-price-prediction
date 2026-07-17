# House Price Prediction System

A Django-based web application that predicts house prices using a
Machine Learning model (Linear Regression) trained with scikit-learn.

## Features
- Home page, About page, Prediction Form, Result page, Prediction History
- Data preprocessing pipeline (missing values, encoding, scaling)
- Trained Linear Regression model saved with Joblib
- Admin module: login, dataset upload, retrain model, view history

## Setup

1. Create a virtual environment and install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Apply migrations:
   ```
   python manage.py migrate
   ```

3. (Optional) Retrain the ML model — a pre-trained model is already included:
   ```
   python predictor/ml/train_model.py
   ```

4. Create a superuser for the admin module:
   ```
   python manage.py createsuperuser
   ```

5. Run the development server:
   ```
   python manage.py runserver
   ```

6. Visit http://127.0.0.1:8000/

## Default admin credentials (created during build, change immediately)
- Username: admin
- Password: admin123

## Switching to MySQL
Edit `houseprice/settings.py` and replace the `DATABASES` dictionary with the
MySQL configuration commented directly below it, then run:
```
pip install mysqlclient
python manage.py migrate
```

## Project Structure
```
houseprice_prediction/
├── manage.py
├── requirements.txt
├── houseprice/          # Django project settings
├── predictor/           # Main app (views, forms, models, templates)
│   ├── ml/               # Dataset, training script, saved model files
│   ├── templates/predictor/
│   └── static/predictor/
```
