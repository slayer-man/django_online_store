from django.apps import AppConfig
from django.shortcuts import render


class CatalogConfig(AppConfig):
    name = 'catalog'

def home(request):
    return render(request, 'catalog/home.html')


def contacts(request):
    context = {'success': False}

    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        print(f'Сообщение от {name} ({phone}): {message}')

        context['success'] = True
        context['name'] = name

    return render(request, 'catalog/contacts.html', context)