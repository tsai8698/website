from django.contrib import admin
from .models import Spot, Event

@admin.register(Spot)
class SpotAdmin(admin.ModelAdmin):
    # 這裡的欄位名稱必須與 models.py 完全對應
    list_display = ('title', 'category', 'order')

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'date')