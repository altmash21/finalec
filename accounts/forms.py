from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile, SellerProfile


class CustomerRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    phone = forms.CharField(max_length=20, required=False)

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email", "password1", "password2")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'
            field.widget.attrs['placeholder'] = field.label

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        
        if commit:
            user.save()
            # Create or get customer profile
            profile, created = Profile.objects.get_or_create(user=user)
            profile.role = 'customer'
            profile.phone = self.cleaned_data.get("phone", "")
            profile.save()
        return user


class SellerRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    
    # Business Information
    business_name = forms.CharField(max_length=200, required=True)
    business_description = forms.CharField(widget=forms.Textarea, required=True)
    business_address = forms.CharField(max_length=255, required=True)
    business_phone = forms.CharField(max_length=20, required=True)
    business_email = forms.EmailField(required=True)
    tax_id = forms.CharField(max_length=50, required=False, help_text="Optional: Business Tax ID")

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email", "password1", "password2")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'
            if field_name == 'business_description':
                field.widget.attrs['rows'] = 3
            field.widget.attrs['placeholder'] = field.label

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        
        if commit:
            user.save()
            # Create or get seller profile
            profile, created = Profile.objects.get_or_create(user=user)
            profile.role = 'seller'
            profile.save()
            
            # Create seller business profile
            SellerProfile.objects.create(
                user=user,
                business_name=self.cleaned_data["business_name"],
                business_description=self.cleaned_data["business_description"],
                business_address=self.cleaned_data["business_address"],
                business_phone=self.cleaned_data["business_phone"],
                business_email=self.cleaned_data["business_email"],
                tax_id=self.cleaned_data.get("tax_id", ""),
            )
        return user


class ProfileUpdateForm(forms.ModelForm):
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    email = forms.EmailField(required=True)

    class Meta:
        model = Profile
        fields = ['phone', 'address', 'city', 'state', 'zipcode', 'country']

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        
        if self.user:
            self.fields['first_name'].initial = self.user.first_name
            self.fields['last_name'].initial = self.user.last_name
            self.fields['email'].initial = self.user.email

        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'

    def save(self, commit=True):
        profile = super().save(commit=False)
        
        if self.user:
            self.user.first_name = self.cleaned_data['first_name']
            self.user.last_name = self.cleaned_data['last_name']
            self.user.email = self.cleaned_data['email']
            
            if commit:
                self.user.save()
        
        if commit:
            profile.save()
        return profile


class SellerProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = SellerProfile
        fields = ['business_name', 'business_description', 'business_address', 
                 'business_phone', 'business_email', 'tax_id', 'bank_account']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'
            if field_name == 'business_description':
                field.widget.attrs['rows'] = 3