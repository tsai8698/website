from django.shortcuts import render

def home(request):
    # 第一頁：個人基本資料
    context = {
        'name': '蔡宛汝',       # 請替換成真實姓名
        'student_id': '41443104', # 請替換成真實學號
        'interests': ['運動', '看動漫', '玩遊戲', '看小說']
    }
    return render(request, 'myapp/home.html', context)

    # 第二頁：最想開發的系統
def dream_system(request):
    context = {
        'system_name': '沉浸式遊戲化運動追蹤系統',
        'description': '是一個將現實運動與虛擬角色養成結合的平台。系統會記錄使用者的日常運動量（如跑步里程、健身次數），並將這些數據轉化為虛擬角色的經驗值與裝備。'
    }
    return render(request, 'myapp/dream_system.html', context)
# Create your views here.
