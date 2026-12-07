from django.shortcuts import render
from catalog.models import Product, Contact


def home(request):
    latest_products = Product.objects.order_by('-created_at')[:5]
    print('Последние 5 созданных продуктов:', latest_products)
    return render(request, 'catalog/home.html', {'latest_products': latest_products})


def contacts(request):
    contact_info = Contact.objects.last()
    context = {
        'success': False,
        'contact': contact_info,
    }

    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        print(f'Сообщение от {name} ({phone}): {message}')

        context['success'] = True
        context['name'] = name

    return render(request, 'catalog/contacts.html', context)
