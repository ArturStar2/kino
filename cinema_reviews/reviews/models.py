from django.db import models
from django.utils import timezone

class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Movie(models.Model):
    title = models.CharField(max_length=200)
    year = models.IntegerField()
    description = models.TextField(blank=True, null=True)
    genres = models.ManyToManyField(Genre)

    def __str__(self):
        return self.title

class Reviewer(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name

class Review(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    reviewer = models.ForeignKey(Reviewer, on_delete=models.CASCADE)
    rating = models.IntegerField()
    text = models.TextField()
    published_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Review for {self.movie.title} by {self.reviewer.name}"