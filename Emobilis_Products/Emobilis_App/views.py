from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Product
from .forms import ProductForm

# Create your views here.

def home(request):
    """Home page view"""
    return render(request, 'index.html')

def product_list(request):
    """Display all products"""
    products = Product.objects.all()
    context = {
        'products': products,
        'title': 'All Products'
    }
    return render(request, 'products/product_list.html', context)

def product_detail(request, pk):
    """Display single product details"""
    product = get_object_or_404(Product, pk=pk)
    context = {
        'product': product,
        'title': f'Product: {product.name}'
    }
    return render(request, 'products/product_detail.html', context)

def product_create(request):
    """Create a new product"""
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Product "{product.name}" was created successfully!')
            return redirect('product_detail', pk=product.pk)
    else:
        form = ProductForm()
    
    context = {
        'form': form,
        'title': 'Add New Product',
        'button_text': 'Create Product'
    }
    return render(request, 'products/product_form.html', context)

def product_update(request, pk):
    """Update an existing product"""
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Product "{product.name}" was updated successfully!')
            return redirect('product_detail', pk=product.pk)
    else:
        form = ProductForm(instance=product)
    
    context = {
        'form': form,
        'product': product,
        'title': f'Edit Product: {product.name}',
        'button_text': 'Update Product'
    }
    return render(request, 'products/product_form.html', context)

def product_delete(request, pk):
    """Delete a product"""
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        product_name = product.name
        product.delete()
        messages.success(request, f'Product "{product_name}" was deleted successfully!')
        return redirect('product_list')
    
    context = {
        'product': product,
        'title': f'Delete Product: {product.name}'
    }
    return render(request, 'products/product_confirm_delete.html', context)