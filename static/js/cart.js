// Cart functionality for E-Commerce Store

document.addEventListener('DOMContentLoaded', function () {
    initializeCartFunctionality();
});

function initializeCartFunctionality() {
    // Initialize add to cart forms
    const addToCartForms = document.querySelectorAll('.add-to-cart-form');
    addToCartForms.forEach(form => {
        form.addEventListener('submit', handleAddToCart);
    });

    // Initialize quantity forms in cart
    const quantityForms = document.querySelectorAll('.quantity-form');
    quantityForms.forEach(form => {
        const input = form.querySelector('input[name="quantity"]');
        if (input) {
            input.addEventListener('change', function () {
                const productId = form.dataset.productId;
                const quantity = parseInt(this.value);
                updateCartQuantity(productId, quantity);
            });
        }
    });

    // Quantity Selector for product detail page
    const quantityInput = document.getElementById('quantity-input');
    const plusBtn = document.querySelector('.plus-btn');
    const minusBtn = document.querySelector('.minus-btn');
    if (quantityInput && plusBtn && minusBtn) {
        plusBtn.addEventListener('click', () => {
            let currentValue = parseInt(quantityInput.value);
            const max = parseInt(quantityInput.max);
            if (currentValue < max) {
                quantityInput.value = currentValue + 1;
            }
        });
        minusBtn.addEventListener('click', () => {
            let currentValue = parseInt(quantityInput.value);
            const min = parseInt(quantityInput.min);
            if (currentValue > min) {
                quantityInput.value = currentValue - 1;
            }
        });
    }
}

// Handle add to cart form submission
function handleAddToCart(e) {
    e.preventDefault();

    const form = e.target;
    const productId = form.dataset.productId;
    const quantityInput = form.querySelector('input[name="quantity"]');
    const quantity = quantityInput ? parseInt(quantityInput.value) : 1;
    const submitBtn = form.querySelector('button[type="submit"]');

    // Validate quantity
    if (quantity < 1) {
        showToast('Please enter a valid quantity.', 'error');
        return;
    }

    // Disable button and show loading
    const originalText = submitBtn.innerHTML;
    submitBtn.disabled = true;
    submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Adding...';

    // Prepare form data
    const formData = new FormData();
    formData.append('quantity', quantity);
    formData.append('csrfmiddlewaretoken', form.querySelector('[name=csrfmiddlewaretoken]').value);

    // Make AJAX request
    fetch(`/cart/add/${productId}/`, {
        method: 'POST',
        body: formData,
        headers: {
            'X-Requested-With': 'XMLHttpRequest'
        }
    })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                // Update cart count in header
                updateCartCount(data.cart_total_items);

                // Show success message
                showToast(data.message, 'success');

                // Add visual feedback
                addToCartAnimation(submitBtn);
            } else {
                showToast('Failed to add item to cart.', 'error');
            }
        })
        .catch(error => {
            console.error('Error:', error);
            showToast('An error occurred. Please try again.', 'error');
        })
        .finally(() => {
            // Re-enable button
            submitBtn.disabled = false;
            submitBtn.innerHTML = originalText;
        });
}

// Update cart quantity
function updateCartQuantity(productId, quantity) {
    if (quantity < 0) return;

    const formData = new FormData();
    formData.append('quantity', quantity);
    formData.append('csrfmiddlewaretoken', document.querySelector('[name=csrfmiddlewaretoken]').value);

    fetch(`/cart/update/${productId}/`, {
        method: 'POST',
        body: formData,
        headers: {
            'X-Requested-With': 'XMLHttpRequest'
        }
    })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                // Update cart count
                updateCartCount(data.cart_total_items);

                // Update cart total price
                updateCartTotal(data.cart_total_price);

                // Update item total price
                updateItemTotal(productId, quantity);

                // Show success message
                showToast(data.message, 'success');

                // If quantity is 0, remove the item from display
                if (quantity === 0) {
                    removeCartItemFromDisplay(productId);
                }
            } else {
                showToast('Failed to update cart.', 'error');
            }
        })
        .catch(error => {
            console.error('Error:', error);
            showToast('An error occurred. Please try again.', 'error');
        });
}

// Remove item from cart
function removeFromCart(productId) {
    if (!confirm('Are you sure you want to remove this item from your cart?')) {
        return;
    }

    const formData = new FormData();
    formData.append('csrfmiddlewaretoken', document.querySelector('[name=csrfmiddlewaretoken]').value);

    fetch(`/cart/remove/${productId}/`, {
        method: 'POST',
        body: formData,
        headers: {
            'X-Requested-With': 'XMLHttpRequest'
        }
    })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                // Update cart count
                updateCartCount(data.cart_total_items);

                // Update cart total price
                updateCartTotal(data.cart_total_price);

                // Remove item from display
                removeCartItemFromDisplay(productId);

                // Show success message
                showToast(data.message, 'success');

                // If cart is empty, redirect to cart page to show empty state
                if (data.cart_total_items === 0) {
                    setTimeout(() => {
                        window.location.reload();
                    }, 1000);
                }
            } else {
                showToast('Failed to remove item from cart.', 'error');
            }
        })
        .catch(error => {
            console.error('Error:', error);
            showToast('An error occurred. Please try again.', 'error');
        });
}

// Update cart count in header
function updateCartCount(count) {
    const cartCountElements = document.querySelectorAll('.cart-count');
    cartCountElements.forEach(element => {
        element.textContent = count;

        // Add animation
        element.style.transform = 'scale(1.3)';
        setTimeout(() => {
            element.style.transform = 'scale(1)';
        }, 200);
    });
}

// Update cart total price
function updateCartTotal(totalPrice) {
    const cartTotalElements = document.querySelectorAll('.cart-total');
    cartTotalElements.forEach(element => {
        element.textContent = formatCurrency(totalPrice);
    });

    // Update final total (including shipping)
    const finalTotalElements = document.querySelectorAll('.final-total');
    finalTotalElements.forEach(element => {
        const shipping = totalPrice >= 50 ? 0 : 5.99;
        element.textContent = formatCurrency(totalPrice + shipping);
    });
}

// Update individual item total
function updateItemTotal(productId, quantity) {
    const cartItem = document.querySelector(`[data-product-id="${productId}"]`);
    if (cartItem) {
        const priceElement = cartItem.querySelector('.item-price');
        const totalElement = cartItem.querySelector('.total-price');

        if (priceElement && totalElement) {
            const priceText = priceElement.textContent.replace('$', '').replace(' each', '');
            const price = parseFloat(priceText);
            const total = price * quantity;
            totalElement.textContent = formatCurrency(total);
        }

        // Update quantity input
        const quantityInput = cartItem.querySelector('input[name="quantity"]');
        if (quantityInput) {
            quantityInput.value = quantity;
        }
    }
}

// Remove cart item from display
function removeCartItemFromDisplay(productId) {
    const cartItem = document.querySelector(`[data-product-id="${productId}"]`);
    if (cartItem) {
        cartItem.style.animation = 'fadeOut 0.3s ease-out forwards';
        setTimeout(() => {
            cartItem.remove();
        }, 300);
    }
}

// Add visual feedback for add to cart
function addToCartAnimation(button) {
    button.style.transform = 'scale(0.95)';
    button.style.backgroundColor = 'var(--success-color)';

    setTimeout(() => {
        button.style.transform = 'scale(1)';
        button.style.backgroundColor = '';
    }, 200);
}

// Utility function to format currency
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

// Add CSS for animations
const cartStyles = document.createElement('style');
cartStyles.textContent = `
    @keyframes fadeOut {
        from {
            opacity: 1;
            transform: translateX(0);
        }
        to {
            opacity: 0;
            transform: translateX(-100%);
        }
    }
    
    .cart-count {
        transition: transform 0.2s ease;
    }
    
    .quantity-controls {
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .qty-btn {
        width: 32px;
        height: 32px;
        border: 1px solid var(--border-color);
        background-color: var(--bg-color);
        border-radius: 4px;
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        transition: var(--transition);
        font-weight: bold;
    }
    
    .qty-btn:hover {
        background-color: var(--primary-color);
        color: var(--text-white);
        border-color: var(--primary-color);
    }
    
    .qty-input {
        width: 60px;
        text-align: center;
        padding: 0.5rem;
        border: 1px solid var(--border-color);
        border-radius: 4px;
    }
    
    .remove-btn {
        background: none;
        border: none;
        color: var(--danger-color);
        cursor: pointer;
        padding: 0.5rem;
        border-radius: 4px;
        transition: var(--transition);
    }
    
    .remove-btn:hover {
        background-color: var(--danger-color);
        color: var(--text-white);
    }
`;
document.head.appendChild(cartStyles);