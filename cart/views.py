from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.http import JsonResponse, HttpResponseForbidden
from store.models import Product
from .cart import Cart


@require_POST
def cart_add(request, product_id):
    if request.user.is_authenticated and request.user.profile.is_seller:
        return HttpResponseForbidden("Sellers are not allowed to add products to the cart.")

    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1))
    cart.add(product=product, quantity=quantity)
    
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_total_items': len(cart),
            'message': f'{product.name} added to cart!'
        })
    
    return redirect('cart:cart_detail')


@require_POST
def cart_remove(request, product_id):
    if request.user.is_authenticated and request.user.profile.is_seller:
        return HttpResponseForbidden("Sellers are not allowed to remove products from the cart.")

    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_total_items': len(cart),
            'cart_total_price': float(cart.get_total_price()),
            'message': f'{product.name} removed from cart!'
        })
    
    return redirect('cart:cart_detail')


@require_POST
def cart_update(request, product_id):
    if request.user.is_authenticated and request.user.profile.is_seller:
        return HttpResponseForbidden("Sellers are not allowed to update the cart.")

    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1))
    
    if quantity > 0:
        cart.add(product=product, quantity=quantity, override_quantity=True)
    else:
        cart.remove(product)
    
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_total_items': len(cart),
            'cart_total_price': float(cart.get_total_price()),
            'message': 'Cart updated!'
        })
    
    return redirect('cart:cart_detail')


def cart_detail(request):
    if request.user.is_authenticated and request.user.profile.is_seller:
        return HttpResponseForbidden("Sellers are not allowed to view the cart.")

    cart = Cart(request)
    return render(request, 'cart/detail.html', {'cart': cart})
