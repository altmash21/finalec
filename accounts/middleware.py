from django.shortcuts import redirect
from django.urls import reverse

class RestrictSellerAccessMiddleware:
    """
    Middleware to restrict sellers from accessing customer-specific pages.
    Sellers will be redirected to their dashboard if they attempt to access restricted pages.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Check if the user is authenticated and is a seller
        if request.user.is_authenticated and hasattr(request.user, 'profile'):
            try:
                if request.user.profile.is_seller:
                    # Define restricted view names for sellers (all customer purchasing functionality)
                    restricted_views = [
                        'home', 'store:home', 'store:product_list', 'store:product_detail', 
                        'store:product_list_by_category', 'cart:cart_detail', 'cart:cart_add', 
                        'cart:cart_remove', 'cart:cart_update', 'orders:checkout', 'orders:order_detail',
                        'accounts:order_history'
                    ]

                    # Match the current view name
                    if request.resolver_match and request.resolver_match.view_name in restricted_views:
                        return redirect('accounts:seller_dashboard')
                        
                    # Also check for path-based restrictions for safety
                    restricted_paths = ['/cart/', '/checkout/', '/orders/', '/products/', '/product/']
                    if any(request.path.startswith(path) for path in restricted_paths):
                        return redirect('accounts:seller_dashboard')
            except:
                # If profile doesn't exist, allow access (will be handled by views)
                pass

        return self.get_response(request)