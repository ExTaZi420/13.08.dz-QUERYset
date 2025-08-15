from django import forms
from .models import Book

class Books(forms.Form):
    class Meta:
        model = Book
        fields = ['title', 'author', 'published_year', 'is_available', 'genre']