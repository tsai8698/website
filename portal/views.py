from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Event, Spot  # 合併引入模型

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

# 統一使用這個地圖 View，確保有抓到資料
def map_view(request):
    # 查詢資料庫中的景點資料
    spots = Spot.objects.all().order_by('order')
    return render(request, 'map.html', {'spots': spots})

def event_list(request):
    events_list = Event.objects.all().order_by('-date')
    query = request.GET.get('q')
    if query:
        events_list = events_list.filter(title__icontains=query)

    paginator = Paginator(events_list, 3)
    page_number = request.GET.get('page')
    events = paginator.get_page(page_number)
    return render(request, 'event_list.html', {'events': events, 'query': query})

def event_detail(request, event_id):
    from django.shortcuts import get_object_or_404
    event = get_object_or_404(Event, id=event_id)
    return render(request, 'event_detail.html', {'event': event})

def contact(request):
    return render(request, 'contact.html')

def story(request):
    return render(request, 'story.html')

def aiot(request):
    return render(request, 'aiot.html')

def nfu_efforts(request):
    return render(request, 'nfu_efforts.html')

def ar_guide(request):
    return render(request, 'ar_guide.html')

def introduction(request):
    return render(request, 'introduction.html')