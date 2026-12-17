"""consultation models"""

from django.db import models
from django.contrib.auth.models import User
from symptoms.models import SymptomReport


class Consultation(models.Model):
    """Text-based remote consultation"""
    STATUS_CHOICES = [
        ('waiting', 'Waiting for provider'),
        ('connected', 'Connected to provider'),
        ('completed', 'Completed'),
        ('referred', 'Referred to another provider'),
    ]
    
    COMMUNICATION_MODES = [
        ('text', 'Text-based'),
        ('audio', 'Audio'),
        ('video', 'Video'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='consultations')
    symptom_report = models.ForeignKey(
        SymptomReport, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True
    )
    provider = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='assigned_consultations'
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='waiting')
    communication_mode = models.CharField(
        max_length=10, 
        choices=COMMUNICATION_MODES, 
        default='text'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Consultation for {self.user.username} - {self.status}"


class Message(models.Model):
    """Chat message in a consultation"""
    consultation = models.ForeignKey(Consultation, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['created_at']
    
    def __str__(self):
        return f"{self.sender.username}: {self.text[:50]}..."