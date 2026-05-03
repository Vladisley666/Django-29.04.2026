from django.http import HttpResponse
from django.shortcuts import redirect
from django.urls import path

# Імітація бази даних
WRITERS_DATA = {
    'Hemingway': {
        'name': 'Ernest Hemingway',
        'bio': 'American novelist, short-story writer, and journalist.',
        'books': {
            'The_Old_Man_and_the_Sea': {'title': 'The Old Man and the Sea', 'year': 1952},
            'The_Sun_Also_Rises': {'title': 'The Sun Also Rises', 'year': 1926},
        }
    },
    'Shakespeare': {
        'name': 'William Shakespeare',
        'bio': 'English playwright, poet, and actor.',
        'books': {
            'Hamlet': {'title': 'Hamlet', 'year': 1603},
        }
    }
}

BOOKS_TOP = {
    1: "The Great Gatsby",
    2: "1984",
    3: "To Kill a Mockingbird",
    4: "Moby Dick",
    5: "War and Peace"
}

# --- Views ---

def home_view(request):
    """Завдання 1: Головна сторінка"""
    return HttpResponse("<h1>Головна</h1><p>Ласкаво просимо до літературного порталу!</p>")

def writers_list_view(request):
    """Завдання 1 та 5: Список письменників та фільтрація за роком"""
    writer_param = request.GET.get('writers')
    year_param = request.GET.get('year')

    if writer_param and year_param:
        if writer_param in WRITERS_DATA:
            year = int(year_param)
            writer_books = WRITERS_DATA[writer_param]['books']
            # Шукаємо книги за роком
            filtered_books = [b['title'] for b in writer_books.values() if b['year'] == year]
            
            if filtered_books:
                books_str = ", ".join(filtered_books)
                return HttpResponse(f"<h1>Книги {writer_param} за {year} рік</h1><p>{books_str}</p>")
            
            # Якщо року немає — переадресація на сторінку письменника
            return redirect(f'/writers/{writer_param}')

    return HttpResponse("<h1>Письменники</h1><ul>" + "".join([f"<li>{w}</li>" for w in WRITERS_DATA]) + "</ul>")

def writer_detail_view(request, name):
    """Завдання 2: Інформація про конкретного письменника"""
    if name in WRITERS_DATA:
        writer = WRITERS_DATA[name]
        return HttpResponse(f"<h1>{writer['name']}</h1><p>{writer['bio']}</p>")
    
    # Якщо письменника немає — переадресація на список
    return redirect('/writers')

def books_top_view(request):
    """Завдання 1: Топ книг"""
    list_items = "".join([f"<li>{rank}. {title}</li>" for rank, title in BOOKS_TOP.items()])
    return HttpResponse(f"<h1>Топ найкращих книг</h1><ul>{list_items}</ul>")

def book_rank_view(request, rank):
    """Завдання 3: Книга за місцем у топі"""
    if rank in BOOKS_TOP:
        return HttpResponse(f"<h1>Місце №{rank}</h1><p>{BOOKS_TOP[rank]}</p>")
    
    # Якщо місця немає — переадресація на Топ
    return redirect('/books')

def writer_book_detail_view(request, name, book_slug):
    """Завдання 4: Конкретна книга письменника"""
    if name in WRITERS_DATA:
        books = WRITERS_DATA[name]['books']
        if book_slug in books:
            book = books[book_slug]
            return HttpResponse(f"<h1>{book['title']}</h1><p>Рік видання: {book['year']}</p>")
        
        # Якщо книги немає — переадресація на сторінку письменника
        return redirect(f'/writers/{name}')
    
    return redirect('/writers')

# --- URL Patterns ---
"""
Додайте це у urls.py:

urlpatterns = [
    path('', home_view),
    path('writers/', writers_list_view),
    path('writers/<str:name>/', writer_detail_view),
    path('writers/<str:name>/<str:book_slug>/', writer_book_detail_view),
    path('books/', books_top_view),
    path('books/<int:rank>/', book_rank_view),
    
    # Для Завдання 5 (приклад з cities) можна додати такий самий маршрут:
    path('cities/', writers_list_view), 
]
"""