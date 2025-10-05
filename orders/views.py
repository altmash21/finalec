from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Order, OrderItem
from cart.cart import Cart
from django.http import HttpResponseForbidden


def checkout(request):
    if request.user.is_authenticated and request.user.profile.is_seller:
        return HttpResponseForbidden("Sellers are not allowed to place orders.")

    cart = Cart(request)
    if len(cart) == 0:
        messages.error(request, 'Your cart is empty.')
        return redirect('cart:cart_detail')
    
    if request.method == 'POST':
        # Create order
        order = Order.objects.create(
            user=request.user if request.user.is_authenticated else None,
            first_name=request.POST['first_name'],
            last_name=request.POST['last_name'],
            email=request.POST['email'],
            address=request.POST['address'],
            city=request.POST['city'],
            state=request.POST['state'],
            zipcode=request.POST['zipcode'],
            total_amount=cart.get_total_price()
        )
        
        # Create order items
        for item in cart:
            OrderItem.objects.create(
                order=order,
                product=item['product'],
                price=item['price'],
                quantity=item['quantity']
            )
        
        # Clear the cart
        cart.clear()
        
        messages.success(request, f'Order {order.id} placed successfully!')
        return redirect('orders:order_detail', order_id=order.id)
    
    # Pre-fill form data for authenticated users
    initial_data = {}
    if request.user.is_authenticated:
        user = request.user
        profile = user.profile
        initial_data = {
            'first_name': user.first_name,
            'last_name': user.last_name,
            'email': user.email,
            'address': profile.address,
            'city': profile.city,
            'state': profile.state,
            'zipcode': profile.zipcode,
        }
    
    return render(request, 'orders/checkout.html', {
        'cart': cart,
        'initial_data': initial_data
    })


def order_detail(request, order_id):
    if request.user.is_authenticated and request.user.profile.is_seller:
        return HttpResponseForbidden("Sellers are not allowed to view order details.")

    order = get_object_or_404(Order, id=order_id)
    
    # Check if user has permission to view this order
    if request.user.is_authenticated and order.user != request.user:
        if not request.user.is_staff:
            messages.error(request, 'You do not have permission to view this order.')
            return redirect('store:home')
    
    return render(request, 'orders/detail.html', {'order': order})
