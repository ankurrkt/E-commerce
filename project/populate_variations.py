#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')
django.setup()

from store.models import Product, Variation

# Laptop products - Color variations (Blue, Black, White)
laptop_products = Product.objects.filter(category__slug='laptops')
laptop_colors = ['Blue', 'Black', 'White']
for product in laptop_products:
    for color in laptop_colors:
        Variation.objects.get_or_create(
            product=product,
            variation_category='color',
            variation_value=color,
            defaults={'is_active': True}
        )
        print(f"Added {color} for {product.product_name}")

# Shoes products - Color variations (Red, Green, Orange)
shoe_products = Product.objects.filter(category__slug='shoes')
shoe_colors = ['Red', 'Green', 'Orange']
for product in shoe_products:
    for color in shoe_colors:
        Variation.objects.get_or_create(
            product=product,
            variation_category='color',
            variation_value=color,
            defaults={'is_active': True}
        )
        print(f"Added {color} for {product.product_name}")

# Shirt products - Size variations (S, M, L, XL)
shirt_products = Product.objects.filter(category__slug='shirts')
shirt_sizes = ['S', 'M', 'L', 'XL']
for product in shirt_products:
    for size in shirt_sizes:
        Variation.objects.get_or_create(
            product=product,
            variation_category='size',
            variation_value=size,
            defaults={'is_active': True}
        )
        print(f"Added {size} for {product.product_name}")

# Jeans products - Size variations (M, L, XL)
jeans_products = Product.objects.filter(category__slug='jeans')
jeans_sizes = ['M', 'L', 'XL']
for product in jeans_products:
    for size in jeans_sizes:
        Variation.objects.get_or_create(
            product=product,
            variation_category='size',
            variation_value=size,
            defaults={'is_active': True}
        )
        print(f"Added {size} for {product.product_name}")

# Perfume products - Scent variations (Floral, Jasmine, Lavender, Aquatic)
perfume_products = Product.objects.filter(category__slug='perfumes')
perfume_scents = ['Floral', 'Jasmine', 'Lavender', 'Aquatic']
for product in perfume_products:
    for scent in perfume_scents:
        Variation.objects.get_or_create(
            product=product,
            variation_category='scent',
            variation_value=scent,
            defaults={'is_active': True}
        )
        print(f"Added {scent} for {product.product_name}")

print("\n=== Variations created successfully! ===")
print(f"Total variations: {Variation.objects.count()}")
