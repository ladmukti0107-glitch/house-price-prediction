from django import forms
from .models import PredictionHistory, Dataset


LOCATION_CHOICES = [
    ('Downtown', 'Downtown'),
    ('Suburb', 'Suburb'),
    ('Rural', 'Rural'),
    ('City Center', 'City Center'),
    ('Outskirts', 'Outskirts'),
]


class HousePredictionForm(forms.Form):
    area = forms.FloatField(
        label='Area (Square Feet)',
        min_value=100,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 1200'})
    )
    bhk = forms.IntegerField(
        label='Number of Bedrooms (BHK)',
        min_value=1, max_value=10,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 3'})
    )
    bathrooms = forms.IntegerField(
        label='Number of Bathrooms',
        min_value=1, max_value=10,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 2'})
    )
    floors = forms.IntegerField(
        label='Number of Floors',
        min_value=1, max_value=10,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 1'})
    )
    parking = forms.ChoiceField(
        label='Parking Available',
        choices=[('1', 'Yes'), ('0', 'No')],
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    house_age = forms.IntegerField(
        label='House Age (Years)',
        min_value=0, max_value=100,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 5'})
    )
    location = forms.ChoiceField(
        label='Location',
        choices=LOCATION_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    furnishing = forms.ChoiceField(
        label='Furnishing Status',
        choices=PredictionHistory.FURNISHING_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'})
    )


class DatasetUploadForm(forms.ModelForm):
    class Meta:
        model = Dataset
        fields = ['file']
        widgets = {
            'file': forms.ClearableFileInput(attrs={'class': 'form-control'})
        }
