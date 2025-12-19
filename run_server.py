import django
from django.conf import settings
from django.test.utils import get_runner

if __name__ == "__main__":
    import os
    os.environ['DJANGO_SETTINGS_MODULE'] = 'backend.settings'
    django.setup()
    
    from accounts.models import User
    
    # Check if user exists
    exists = User.objects.filter(email="admin@hrms.com").exists()
    print(f"User exists: {exists}")
    
    if not exists:
        user = User.objects.create_superuser(
            email="admin@hrms.com",
            password="Admin@1234"
        )
        print(f"Created user: {user.email}")
    else:
        print("User already exists")
    
    # Now start server
    from django.core.management import execute_from_command_line
    execute_from_command_line(['manage.py', 'runserver', '0.0.0.0:8000'])
