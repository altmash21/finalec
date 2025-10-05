from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile, SellerProfile
from .forms import CustomerRegistrationForm, SellerRegistrationForm, ProfileUpdateForm, SellerProfileUpdateForm
from orders.models import Order
from django.db.models import Sum, Count
from store.models import Product
from django.urls import reverse
from django.http import JsonResponse
from django.views.decorators.http import require_POST


def register_choice(request):
    """View to let users choose between customer or seller registration"""
    return render(request, 'accounts/register_choice.html')


def register_customer(request):
    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Customer account created for {username}! You can now log in.')
            return redirect('accounts:login')
    else:
        form = CustomerRegistrationForm()
    return render(request, 'accounts/register_customer.html', {'form': form})


def register_seller(request):
    if request.method == 'POST':
        form = SellerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')

            # Create SellerProfile
            SellerProfile.objects.create(
                user=user,
                business_name=form.cleaned_data['business_name'],
                business_description=form.cleaned_data['business_description'],
                business_address=form.cleaned_data['business_address'],
                business_phone=form.cleaned_data['business_phone'],
                business_email=form.cleaned_data['business_email'],
                tax_id=form.cleaned_data.get('tax_id', '')
            )

            # Set user role to seller
            user.profile.role = 'seller'
            user.profile.save()

            messages.success(request, f'Seller account created for {username}! Your account is pending approval.')
            return redirect('accounts:login')
    else:
        form = SellerRegistrationForm()
    return render(request, 'accounts/register_seller.html', {'form': form})


# Legacy register view (redirects to choice)
def register(request):
    return redirect('accounts:register_choice')


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')

            # Redirect based on user role
            if user.profile.is_seller:
                return redirect('accounts:seller_dashboard')
            return redirect('store:home')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'accounts/login.html')


def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('store:home')


@login_required
def profile(request):
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, instance=request.user.profile, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('accounts:profile')
    else:
        form = ProfileUpdateForm(instance=request.user.profile, user=request.user)
    
    context = {
        'form': form,
        'user': request.user,
        'profile': request.user.profile
    }
    return render(request, 'accounts/profile.html', context)


@login_required
def seller_dashboard(request):
    """Dashboard for sellers to manage their business"""
    if not request.user.profile.is_seller:
        messages.error(request, 'Access denied. Seller account required.')
        return redirect('store:home')
    
    try:
        seller_profile = request.user.seller_profile
    except SellerProfile.DoesNotExist:
        messages.error(request, 'Seller profile not found.')
        return redirect('accounts:profile')
    
    # Get seller's products and orders
    products = request.user.products.all()[:10]  # Recent products

    # Get all orders for the seller
    all_orders = Order.objects.filter(items__product__seller=request.user).distinct()

    # Slice the orders for recent display
    orders = all_orders[:10]

    # Count pending orders from the full queryset
    pending_orders = all_orders.filter(order_status='pending').count()
    
    context = {
        'seller_profile': seller_profile,
        'products': products,
        'orders': orders,
        'total_products': request.user.products.count(),
        'pending_orders': pending_orders,
    }
    return render(request, 'accounts/seller_dashboard.html', context)


@login_required
def seller_analytics(request):
    """Simple analytics view for sellers"""
    if not request.user.profile.is_seller:
        messages.error(request, 'Access denied. Seller account required.')
        return redirect('store:home')

    # Orders that include seller's products
    seller_orders = Order.objects.filter(items__product__seller=request.user).distinct()

    total_sales = seller_orders.aggregate(total=Sum('total_amount'))['total'] or 0
    total_orders = seller_orders.count()
    recent_orders = seller_orders.order_by('-created')[:10]

    # Top product by number of items sold
    top_product_qs = Product.objects.filter(order_items__order__in=seller_orders).annotate(sold=Count('order_items__quantity')).order_by('-sold')
    top_product = top_product_qs.first() if top_product_qs.exists() else None

    context = {
        'total_sales': total_sales,
        'total_orders': total_orders,
        'recent_orders': recent_orders,
        'top_product': top_product,
    }
    return render(request, 'accounts/seller_analytics.html', context)


@login_required
def seller_orders(request):
    if not request.user.profile.is_seller:
        messages.error(request, 'Access denied. Seller account required.')
        return redirect('store:home')

    orders = Order.objects.filter(items__product__seller=request.user).distinct().order_by('-created')
    return render(request, 'accounts/seller_orders.html', {'orders': orders})


@login_required
def seller_profile_edit(request):
    """Edit seller business profile"""
    if not request.user.profile.is_seller:
        messages.error(request, 'Access denied. Seller account required.')
        return redirect('store:home')
    
    try:
        seller_profile = request.user.seller_profile
    except SellerProfile.DoesNotExist:
        messages.error(request, 'Seller profile not found.')
        return redirect('accounts:profile')
    
    if request.method == 'POST':
        profile_form = ProfileUpdateForm(request.POST, instance=request.user.profile)
        seller_form = SellerProfileUpdateForm(request.POST, instance=seller_profile)
        
        if profile_form.is_valid() and seller_form.is_valid():
            profile_form.save()
            seller_form.save()
            messages.success(request, 'Business profile updated successfully!')
            return redirect('accounts:seller_dashboard')
    else:
        profile_form = ProfileUpdateForm(instance=request.user.profile)
        seller_form = SellerProfileUpdateForm(instance=seller_profile)
    
    context = {
        'profile_form': profile_form,
        'seller_form': seller_form,
        'seller_profile': seller_profile
    }
    return render(request, 'accounts/seller_profile_edit.html', context)


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created')
    return render(request, 'accounts/order_history.html', {'orders': orders})


@require_POST
@login_required
def update_order_status(request, order_id):
    if not request.user.profile.is_seller:
        return JsonResponse({'error': 'Access denied. Seller account required.'}, status=403)

    order = get_object_or_404(Order, id=order_id, items__product__seller=request.user)
    new_status = request.POST.get('status')

    if new_status not in dict(Order.ORDER_STATUS_CHOICES):
        return JsonResponse({'error': 'Invalid status.'}, status=400)

    order.order_status = new_status
    order.save()

    return JsonResponse({'success': True, 'new_status': new_status})
