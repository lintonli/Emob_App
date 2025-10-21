from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    """Form for creating and updating products"""
    
    class Meta:
        model = Product
        fields = ['name', 'description', 'image']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter product name'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter product description'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control-file'
            })
        }
        
    def clean_name(self):
        """Custom validation for product name"""
        name = self.cleaned_data['name']
        if len(name) < 3:
            raise forms.ValidationError("Product name must be at least 3 characters long.")
        return name