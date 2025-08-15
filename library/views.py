from django.shortcuts import render
from .models import Book

# Create your views here.

def index(request):
    book1 = Book.objects.create(
        title='Dune', 
        author='Frank Herbert', 
        published_year=1965, 
        genre='sci-fi')
    book1.save()

    book2 = Book.objects.create(
        title="1984", 
        author="Джордж Оруэлл",
        published_year= 1949, 
        genre="sci-fi")
    book2.save()

    book3 = Book.objects.create(
        title="Мастер и Маргарита", 
        author="Михаил Булгаков", 
        published_year=1967, 
        genre="fantasy")
    book3.save()

    book4 = Book.objects.create(
        title="Тонкое искусство пофигизма", 
        author="Марк Мэнсон", 
        published_year=2016, 
        genre="non-fiction")
    book4.save()

    book5 = Book.objects.create(
        title="Песнь Ахилла", 
        author="Мэдлин Миллер", 
        published_year=2011, 
        genre="fantasy")
    book5.save()
    return render(request, "index.html", {'books': [book1, book2,book3, book4,book5]})


# books_after_2010 = Book.objects.filter(published_year__gte=2010)
# print(str(books_after_2010.query))

# print(Book.objects.exists())
# if not Book.objects.exists():
#     print("В базе нет ни одной книги!")
# else:
#     print("Книги есть, но возможно не после 2010 года")

# print(Book.objects.values_list('published_year', flat=True).distinct())


# books = Book.objects.filter(published_year__gt=2010)
# print(books)

fantasy_available_books = Book.objects.filter(
    genre="fantasy",          
    is_available=True)
print(fantasy_available_books)
