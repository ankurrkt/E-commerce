#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')
django.setup()

from store.models import Variation
from category.models import Category

print("=== Categories ===")
for c in Category.objects.all():
    print(f"{c.category_name} -> {c.slug}")

print("\n=== Variations ===")
for v in Variation.objects.all()[:20]:
    print(f"{v.product.product_name} - {v.variation_category}: {v.variation_value}")
