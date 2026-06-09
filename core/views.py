from django.shortcuts import render

# Create your views here.

def tasks_view(request):
    tasks = [
        {'title': 'Купить продукты', 'time': '09:00', 'completed': True, 'category': 'Быт'},
        {'title': 'Написать отчёт', 'time': '11:00', 'completed': False, 'category': 'Работа'},
        {'title': 'Позвонить врачу', 'time': '13:00', 'completed': False, 'category': 'Здоровье'},
        {'title': 'Код ревью', 'time': '15:00', 'completed': True, 'category': 'Работа'},
        {'title': 'Уборка', 'time': '18:00', 'completed': False, 'category': 'Быт'},
    ]
    tasks = sorted(tasks, key=lambda t: t['category'])
    return render(request, 'tasks.html', {'tasks': tasks})

