from django.http import HttpResponse
from django.urls import path, re_path

def get_navigation():
    """Завдання 4: Механізм посилань для переходу між розділами"""
    return """
    <nav style="background-color: #f4f4f4; padding: 10px; border-bottom: 1px solid #ccc;">
        <a href="/">Головна</a> | 
        <a href="/news/">Новини</a> | 
        <a href="/management/">Керівництво</a> | 
        <a href="/facts/">Факти</a> | 
        <a href="/contacts/">Контакти</a> | 
        <a href="/history/">Історія</a>
    </nav>
    """

def index_view(request):
    """Завдання 1: Розділ 'Головна'"""
    html = get_navigation() + "<h1>Головна сторінка</h1><p>Ласкаво просимо до інформаційного порталу нашого міста.</p>"
    return HttpResponse(html)

def news_view(request, *args, **kwargs):
    """Завдання 1 та 2: Розділ 'Новини міста' з обробкою будь-яких підпапок"""
    html = get_navigation() + "<h1>Новини міста</h1><p>Тут відображаються найсвіжіші події.</p>"
    return HttpResponse(html)

def management_view(request, *args, **kwargs):
    """Завдання 1 та 2: Розділ 'Голови міста'"""
    html = get_navigation() + "<h1>Керівництво міста</h1><p>Інформація про міську владу та голів.</p>"
    return HttpResponse(html)

def facts_view(request, *args, **kwargs):
    """Завдання 1 та 2: Розділ 'Факти про місто'"""
    html = get_navigation() + "<h1>Цікаві факти</h1><p>Дізнайтеся більше про досягнення та особливості нашого міста.</p>"
    return HttpResponse(html)

def contacts_view(request, *args, **kwargs):
    """Завдання 1 та 2: Розділ 'Контакти'"""
    html = get_navigation() + "<h1>Контактні телефони</h1><p>Гаряча лінія міста: 15-80<br>Екстрені служби: 101, 102, 103.</p>"
    return HttpResponse(html)

def history_view(request, subpage=None):
    """Завдання 3: Розділ 'Історія' та його підрозділи"""
    sub_nav = """
    <div style="margin: 10px 0;">
        <a href="/history/">Загальна історія</a> | 
        <a href="/history/people/">Відомі мешканці</a> | 
        <a href="/history/photos/">Історичні фото</a>
    </div>
    """
    
    if subpage == 'people':
        content = "<h1>Відомі мешканці</h1><p>Біографії людей, які прославили наше місто.</p>"
    elif subpage == 'photos':
        content = "<h1>Історичні фотографії</h1><p>Перегляд архівних світлин нашого міста.</p>"
    else:
        content = "<h1>Загальна історія</h1><p>Нариси про заснування та розвиток міста протягом століть.</p>"
    
    return HttpResponse(get_navigation() + sub_nav + content)

# Приклад конфігурації URL (urls.py)
"""
urlpatterns = [
    path('', index_view),
    
    # Завдання 2: re_path дозволяє ігнорувати некоректні піддиректорії
    re_path(r'^news(/.*)?$', news_view),
    re_path(r'^management(/.*)?$', management_view),
    re_path(r'^facts(/.*)?$', facts_view),
    re_path(r'^contacts(/.*)?$', contacts_view),
    
    # Завдання 3: Маршрути для історії
    path('history/', history_view),
    path('history/people/', history_view, {'subpage': 'people'}),
    path('history/photos/', history_view, {'subpage': 'photos'}),
]
"""