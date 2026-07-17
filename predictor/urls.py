from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('predict/', views.predict_form, name='predict_form'),
    path('result/<int:pk>/', views.result, name='result'),
    path('history/', views.history_list, name='history'),
    path('manage/login/', views.admin_login, name='admin_login'),
    path('manage/logout/', views.admin_logout, name='admin_logout'),
    path('manage/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('manage/retrain/', views.retrain_model, name='retrain_model'),
]
