from django.shortcuts import render

def home(request):
    books = [
        {"title": "Cravings of a Village Heart", "author": "Nani", "price": 1000},
        {"title": "Amma Diary Konni Pagilu", "author": "VVV", "price": 12000},
        {"title": "A Father's Story", "author": "NNNN", "price": 10000},
        {"title": "Harry Potter Series", "author": "J.K. Rowling", "price": 20000}
    ]
    return render(request, 'store/index.html', {'books': books})  # ✅ This line here

