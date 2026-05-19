from django.db import models

class Event(models.Model):
    title = models.CharField(max_length=100) # [cite: 26]
    description = models.TextField() # [cite: 27]
    date = models.DateField() # [cite: 28]
    # 新增圖片欄位，upload_to 會把圖片存放在 static/event_pics 資料夾下
    image = models.ImageField(upload_to='event_pics/', blank=True, null=True)

    def __str__(self):
        return self.title
from django.db import models

class Spot(models.Model):
    title = models.CharField(max_length=100, verbose_name="景點名稱")
    description = models.TextField(verbose_name="景點描述")

    # 注意這裡的逗號和括號
    image = models.ImageField(
        upload_to='spots/',
        verbose_name="景點圖片",
        blank=True,
        null=True
    )

    google_maps_link = models.URLField(
        max_length=500,
        verbose_name="Google Maps 連結",
        blank=True,
        null=True
    )

    # 這個也要確認一下
    category = models.CharField(max_length=50, default="體驗活動", verbose_name="類別標籤")
    address = models.CharField(max_length=255, default="水井村", verbose_name="詳細地址")
    color_code = models.CharField(max_length=10, default="#11CAA0", verbose_name="邊框顏色代碼")
    order = models.IntegerField(default=0, verbose_name="排序")

    def __str__(self):
        return self.title