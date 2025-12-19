#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from accounts.models import User

# Create superuser
if not User.objects.filter(email="admin@hrms.com").exists():
    User.objects.create_superuser(email="admin@hrms.com", password="Admin@1234")
    print("✅ Superuser created: admin@hrms.com / Admin@1234")
else:
    user = User.objects.get(email="admin@hrms.com")
    user.set_password("Admin@1234")
    user.save()
    print("✅ Superuser updated: admin@hrms.com / Admin@1234")

# List all users
users = User.objects.all()
print(f"\n📋 Total users: {users.count()}")
for user in users:
    print(f"  - {user.email} (is_superuser: {user.is_superuser})")
