"""assessment models"""

from django.db import models
from django.contrib.auth.models import User


class ConditionGroup(models.Model):
    """SRH condition groups that the assessment can identify"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    urgency_default = models.CharField(
        max_length=20,
        choices=[
            ('emergency', 'Emergency'),
            ('soon', 'See a provider soon'),
            ('selfcare', 'Self-care'),
        ],
        default='soon'
    )
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name


class ConditionSymptomMatch(models.Model):
    """Matches symptoms to condition groups"""
    condition = models.ForeignKey(ConditionGroup, on_delete=models.CASCADE)
    symptom_type = models.CharField(max_length=50)
    severity_min = models.IntegerField(default=1)
    severity_max = models.IntegerField(default=4)
    keyword_match = models.TextField(help_text='Comma-separated keywords that match')
    
    class Meta:
        unique_together = ['condition', 'symptom_type']
    
    def __str__(self):
        return f"{self.condition.name} + {self.symptom_type}"


class AssessmentResult(models.Model):
    """Store assessment results for a user"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    report = models.ForeignKey('symptoms.SymptomReport', on_delete=models.CASCADE)
    condition_group = models.ForeignKey(ConditionGroup, on_delete=models.SET_NULL, null=True)
    urgency = models.CharField(max_length=20, choices=[
        ('emergency', 'Emergency'),
        ('soon', 'See a provider soon'),
        ('selfcare', 'Self-care'),
    ])
    next_step = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.condition_group.name} ({self.urgency})"