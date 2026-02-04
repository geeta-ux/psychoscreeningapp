from django.db import models
from django.contrib.auth.models import User

class ScreeningQuestion(models.Model):
    DOMAIN_CHOICES = [
        ('mood', 'Mood'),
        ('anxiety', 'Anxiety'),
        ('sleep', 'Sleep'),
        ('cognition', 'Cognition'),
        ('regulation', 'Emotional Regulation'),
        ('social', 'Social Functioning'),
        ('function', 'Functional Capacity'),
        ('duration', 'Duration'),
    ]
    text = models.TextField()
    domain = models.CharField(max_length=20, choices=DOMAIN_CHOICES)
    order = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.domain}: {self.text[:50]}"

class ScreeningChoice(models.Model):
    question = models.ForeignKey(ScreeningQuestion, related_name='choices', on_delete=models.CASCADE)
    text = models.CharField(max_length=255)
    score = models.IntegerField()  # 0 to 3

    def __str__(self):
        return f"{self.question.id} - {self.text} ({self.score})"

class ScreeningResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    session_id = models.CharField(max_length=255, null=True, blank=True)
    domain_scores = models.JSONField()  # e.g., {"mood": 4, "anxiety": 2, ...}
    risk_level = models.CharField(max_length=20)  # Low, Medium, High
    recommendation = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Result {self.id} - {self.risk_level} at {self.created_at}"
