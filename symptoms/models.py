"""symptoms models"""

from django.db import models
from django.contrib.auth.models import User


class SymptomReport(models.Model):
    """User symptom reports for assessment"""
    SYMPTOM_TYPES = [
        ('abdominal', 'Abdominal/Pelvic pain'),
        ('vaginal', 'Vaginal discharge/irritation'),
        ('menstrual', 'Menstrual irregularities'),
        ('general', 'General symptoms'),
        ('urinary', 'Urinary symptoms'),
        ('pain', 'Pain'),
        ('other', 'Other'),
    ]
    
    SEVERITY_CHOICES = [
        (1, 'Mild'),
        (2, 'Moderate'),
        (3, 'Severe'),
        (4, 'Very Severe'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    symptom_type = models.CharField(max_length=50, choices=SYMPTOM_TYPES, default='general')
    duration = models.CharField(max_length=100, help_text='e.g., "2 days", "since last month"')
    severity = models.IntegerField(choices=SEVERITY_CHOICES, default=1)
    location = models.CharField(max_length=100, blank=True)
    additional_info = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.symptom_type} ({self.severity})"