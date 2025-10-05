from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    """Form for sellers to add or update products"""
    # Allow multiple images to be uploaded alongside the product
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'stock', 'category', 'image']