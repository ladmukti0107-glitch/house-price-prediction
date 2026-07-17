from django.contrib import admin
from .models import PredictionHistory, Dataset


@admin.register(PredictionHistory)
class PredictionHistoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'location', 'area', 'bhk', 'bathrooms', 'predicted_price', 'created_at')
    list_filter = ('location', 'furnishing', 'parking')
    search_fields = ('location',)
    ordering = ('-created_at',)


@admin.register(Dataset)
class DatasetAdmin(admin.ModelAdmin):
    list_display = ('id', 'file', 'uploaded_at', 'trained')
