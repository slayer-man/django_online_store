from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404, redirect
from catalog.models import Product, Contact, Feedback
from catalog.forms import ProductForm


def home(request):
    products_list = Product.objects.all()
    paginator = Paginator(products_list, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'catalog/home.html', {'page_obj': page_obj})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'catalog/product_detail.html', {'product': product})


def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('catalog:home')
    else:
        form = ProductForm()
    return render(request, 'catalog/product_form.html', {'form': form})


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

        Feedback.objects.create(
            name=name,
            phone=phone,
            message=message
        )

        context['success'] = True
        context['name'] = name

    return render(request, 'catalog/contacts.html', context)
