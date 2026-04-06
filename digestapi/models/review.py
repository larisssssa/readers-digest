from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from django.contrib.auth.models import User
from .book import Book


class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user_review")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="book_review")
    rating = models.IntegerField(
        validators=[MaxValueValidator(10), MinValueValidator(1)]
    )
    comment = models.TextField()
    date_added = models.DateField(auto_now_add=True)
