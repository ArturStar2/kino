from django.shortcuts import render, get_object_or_404
from django.db import models
from .models import Movie, Reviewer

def home(request):
    movies = Movie.objects.all()
    for movie in movies:
        reviews = movie.review_set.all()
        movie.avg_rating = reviews.aggregate(models.Avg('rating'))['rating__avg'] or 0
        movie.review_count = reviews.count()
    return render(request, 'home.html', {'movies': movies})

def movie_detail(request, id):
    movie = get_object_or_404(Movie, id=id)
    reviews = movie.review_set.all()
    avg_rating = reviews.aggregate(models.Avg('rating'))['rating__avg'] or 0
    return render(request, 'movie_detail.html', {
        'movie': movie,
        'reviews': reviews,
        'avg_rating': avg_rating,
    })

def reviewer_detail(request, id):
    reviewer = get_object_or_404(Reviewer, id=id)
    reviews = reviewer.review_set.all()
    return render(request, 'reviewer_detail.html', {
        'reviewer': reviewer,
        'reviews': reviews,
    })