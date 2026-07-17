from django.db import models


class PredictionHistory(models.Model):
    FURNISHING_CHOICES = [
        ('Furnished', 'Furnished'),
        ('Semi-Furnished', 'Semi-Furnished'),
        ('Unfurnished', 'Unfurnished'),
    ]

    area = models.FloatField(help_text="Area in square feet")
    bhk = models.IntegerField(help_text="Number of bedrooms")
    bathrooms = models.IntegerField(help_text="Number of bathrooms")
    floors = models.IntegerField(help_text="Number of floors")
    parking = models.BooleanField(default=False)
    house_age = models.IntegerField(help_text="Age of house in years")
    location = models.CharField(max_length=100)
    furnishing = models.CharField(max_length=20, choices=FURNISHING_CHOICES)
    predicted_price = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Prediction Histories'

    def __str__(self):
        return f"{self.location} | {self.area} sqft | Rs.{self.predicted_price:,.2f}"


class Dataset(models.Model):
    file = models.FileField(upload_to='datasets/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    trained = models.BooleanField(default=False)

    def __str__(self):
        return f"Dataset uploaded at {self.uploaded_at}"
