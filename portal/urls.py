from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    # --- 新增以下分支頁面 ---
    path('introduction/', views.introduction, name='introduction'),
    path('story/', views.story, name='story'),
    path('about/aiot/', views.aiot, name='aiot'),
    path('about/nfu/', views.nfu_efforts, name='nfu_efforts'),
    path('about/ar/', views.ar_guide, name='ar_guide'),
    # 在 urls.py 中
    path('map/', views.map_view, name='village_map'), # 名稱要對應你的 view
    # -----------------------
    path('events/', views.event_list, name='event_list'),
    path('events/<int:event_id>/', views.event_detail, name='event_detail'),
    path('contact/', views.contact, name='contact'),
]