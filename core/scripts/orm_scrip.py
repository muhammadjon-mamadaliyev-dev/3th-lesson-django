from . .models import Book


def run():
    books = Book.objects.filter(author__startswith='microsoft')
    book = Book(name='Mukhammadjan', author='Dadam', price=2000)
    
    book.save()
    
    print(book)