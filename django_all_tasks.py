from django.http import HttpResponse
from django.shortcuts import redirect
from django.urls import path, re_path
from datetime import datetime, date, timedelta

# --- Имитация базы данных для Части 3 ---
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

# --- Общая навигация для всех заданий ---
def get_main_nav():
    return """
    <nav style="background-color: #333; padding: 10px; color: white;">
        <strong>Часть 1:</strong> 
        <a href="/datetime/" style="color: #fff;">Дата</a> | 
        <a href="/multiplication/" style="color: #fff;">Таблица</a> | 
        <a href="/programmer-day/" style="color: #fff;">День прогера</a> 
        <span style="margin: 0 15px;">|</span>
        <strong>Часть 2 (Город):</strong> 
        <a href="/city/" style="color: #fff;">Главная</a> | 
        <a href="/city/news/" style="color: #fff;">Новости</a> | 
        <a href="/city/history/" style="color: #fff;">История</a>
        <span style="margin: 0 15px;">|</span>
        <strong>Часть 3 (Книги):</strong> 
        <a href="/writers/" style="color: #fff;">Писатели</a> | 
        <a href="/books/" style="color: #fff;">Топ книг</a>
    </nav>
    <hr>
    """

# --- ЧАСТЬ 1: Базовые функции ---

def current_datetime_view(request):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return HttpResponse(get_main_nav() + f"<h1>Поточна дата та час:</h1><p>{now}</p>")

def multiplication_table_view(request):
    html = get_main_nav() + "<h1>Таблиця множення</h1><table border='1' cellpadding='5'>"
    for i in range(1, 11):
        html += "<tr>"
        for j in range(1, 11):
            html += f"<td>{i} * {j} = {i * j}</td>"
        html += "</tr>"
    html += "</table>"
    return HttpResponse(html)

def programmers_day_view(request):
    current_year = datetime.now().year
    prog_day = date(current_year, 1, 1) + timedelta(days=255)
    return HttpResponse(get_main_nav() + f"<h1>День програміста:</h1><p>{prog_day.strftime('%d.%m.%Y')}</p>")

# --- ЧАСТЬ 2: Информационный портал города ---

def city_index_view(request):
    return HttpResponse(get_main_nav() + "<h1>Головна міста</h1><p>Ласкаво просимо до нашого міста!</p>")

def city_news_view(request, *args, **kwargs):
    return HttpResponse(get_main_nav() + "<h1>Новини міста</h1><p>Сьогодні сонячно и спокійно.</p>")

def city_management_view(request, *args, **kwargs):
    return HttpResponse(get_main_nav() + "<h1>Керівництво</h1><p>Мер міста: Іваненко І.І.</p>")

def city_history_view(request, subpage=None):
    content = "<h1>Історія міста</h1>"
    if subpage == 'people': content = "<h1>Відомі мешканці</h1>"
    elif subpage == 'photos': content = "<h1>Історичні фото</h1>"
    return HttpResponse(get_main_nav() + content + '<br><a href="/city/history/people/">Люди</a> | <a href="/city/history/photos/">Фото</a>')

# --- ЧАСТЬ 3: Писатели и книги ---

def writers_list_view(request):
    writer_param = request.GET.get('writers')
    year_param = request.GET.get('year')
    
    if writer_param and year_param:
        if writer_param in WRITERS_DATA:
            year = int(year_param)
            books = [b['title'] for b in WRITERS_DATA[writer_param]['books'].values() if b['year'] == year]
            if books:
                return HttpResponse(get_main_nav() + f"<h1>Книги {writer_param} за {year}</h1><p>{', '.join(books)}</p>")
            return redirect(f'/writers/{writer_param}/')
            
    list_html = "".join([f'<li><a href="/writers/{w}/">{w}</a></li>' for w in WRITERS_DATA])
    return HttpResponse(get_main_nav() + f"<h1>Письменники</h1><ul>{list_html}</ul>")

def writer_detail_view(request, name):
    if name in WRITERS_DATA:
        w = WRITERS_DATA[name]
        books_links = "".join([f'<li><a href="/writers/{name}/{slug}/">{slug}</a></li>' for slug in w['books']])
        return HttpResponse(get_main_nav() + f"<h1>{w['name']}</h1><p>{w['bio']}</p><h3>Книги:</h3><ul>{books_links}</ul>")
    return redirect('/writers/')

def writer_book_detail_view(request, name, book_slug):
    if name in WRITERS_DATA and book_slug in WRITERS_DATA[name]['books']:
        book = WRITERS_DATA[name]['books'][book_slug]
        return HttpResponse(get_main_nav() + f"<h1>{book['title']}</h1><p>Рік: {book['year']}</p>")
    return redirect(f'/writers/{name}/') if name in WRITERS_DATA else redirect('/writers/')

def books_top_view(request):
    list_html = "".join([f'<li>{rank}. <a href="/books/{rank}/">{title}</a></li>' for rank, title in BOOKS_TOP.items()])
    return HttpResponse(get_main_nav() + f"<h1>Топ книг</h1><ul>{list_html}</ul>")

def book_rank_view(request, rank):
    if rank in BOOKS_TOP:
        return HttpResponse(get_main_nav() + f"<h1>Місце №{rank}</h1><p>{BOOKS_TOP[rank]}</p>")
    return redirect('/books/')

# --- КОНФИГУРАЦИЯ URLS.PY ---
"""
Скопируйте этот список в ваш файл urls.py проекта:

from django.urls import path, re_path
from .views import * # Замените на корректные импорты из вашего файла

urlpatterns = [
    # Часть 1
    path('datetime/', current_datetime_view),
    path('multiplication/', multiplication_table_view),
    path('programmer-day/', programmers_day_view),

    # Часть 2
    path('city/', city_index_view),
    re_path(r'^city/news(/.*)?$', city_news_view),
    re_path(r'^city/management(/.*)?$', city_management_view),
    path('city/history/', city_history_view),
    path('city/history/people/', city_history_view, {'subpage': 'people'}),
    path('city/history/photos/', city_history_view, {'subpage': 'photos'}),

    # Часть 3
    path('writers/', writers_list_view),
    path('writers/<str:name>/', writer_detail_view),
    path('writers/<str:name>/<str:book_slug>/', writer_book_detail_view),
    path('books/', books_top_view),
    path('books/<int:rank>/', book_rank_view),
]
"""