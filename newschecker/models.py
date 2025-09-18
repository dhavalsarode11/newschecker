from django.db import models

class NewsItem(models.Model):
    text = models.TextField()
    verdict = models.CharField(max_length=20)
    explanation = models.TextField()
    verified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.text[:50]}... ({self.verdict})"
