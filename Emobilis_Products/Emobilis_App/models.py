from django.db import models
from django.urls import reverse

# Create your models here.

class Product(models.Model):
    """Product model with id, name, description and image fields"""
    name = models.CharField(max_length=200, help_text="Product name")
    description = models.TextField(help_text="Product description")
    image = models.ImageField(upload_to='products/', blank=True, null=True, help_text="Product image")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Product"
        verbose_name_plural = "Products"
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('product_detail', kwargs={'pk': self.pk})
