from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden
from .models import Category, Product
from .forms import ProductForm
from .models import ProductImage


def product_list(request, category_slug=None):
    if request.user.is_authenticated and request.user.profile.is_seller:
        messages.error(request, "Sellers are not allowed to browse products.")
        return redirect('accounts:seller_dashboard')

    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    
    # Search functionality
    query = request.GET.get('q')
    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )
    
    # Price filtering
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)
    
    # Pagination
    paginator = Paginator(products, 12)  # Show 12 products per page
    page = request.GET.get('page')
    try:
        products = paginator.page(page)
    except PageNotAnInteger:
        products = paginator.page(1)
    except EmptyPage:
        products = paginator.page(paginator.num_pages)
    
    context = {
        'category': category,
        'categories': categories,
        'products': products,
        'query': query,
        'min_price': min_price,
        'max_price': max_price,
    }
    return render(request, 'store/product/list.html', context)


def product_detail(request, slug):
    if request.user.is_authenticated and request.user.profile.is_seller:
        messages.error(request, "Sellers are not allowed to view product details.")
        return redirect('accounts:seller_dashboard')

    product = get_object_or_404(Product, slug=slug, available=True)
    related_products = Product.objects.filter(
        category=product.category, 
        available=True
    ).exclude(id=product.id)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'store/product/detail.html', context)


def home(request):
    if request.user.is_authenticated and request.user.profile.is_seller:
        messages.error(request, "Sellers are not allowed to access the homepage.")
        return redirect('accounts:seller_dashboard')

    featured_products = Product.objects.filter(featured=True, available=True)[:8]
    latest_products = Product.objects.filter(available=True)[:8]
    categories = Category.objects.all()[:6]
    
    context = {
        'featured_products': featured_products,
        'latest_products': latest_products,
        'categories': categories,
    }
    return render(request, 'store/home.html', context)


@login_required
def add_product(request):
    """View for sellers to add new products"""
    # Ensure user is an approved seller
    if not getattr(request.user, 'profile', None) or not request.user.profile.is_seller or not getattr(request.user, 'seller_profile', None) or not request.user.seller_profile.can_sell:
        messages.error(request, 'Access denied. Only approved sellers can add products.')
        return redirect('accounts:seller_dashboard')

    categories = Category.objects.all()

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.seller = request.user
            product.save()
            # Handle additional uploaded images
            images = request.FILES.getlist('images')
            for img in images:
                ProductImage.objects.create(product=product, image=img)

            messages.success(request, 'Product added successfully!')
            return redirect('accounts:seller_dashboard')
    else:
        form = ProductForm()

    return render(request, 'store/add_product.html', {'form': form, 'categories': categories})
