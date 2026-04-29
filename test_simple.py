import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.users.serializers import UserRegistrationSerializer

print("Testing registration serializer...")

# Test with simple data
test_data = {
    'email': 'test@example.com',
    'password': 'test123',
    'password_confirm': 'test123',
    'first_name': 'Test',
    'last_name': 'User'
}

serializer = UserRegistrationSerializer(data=test_data)
print(f"Is valid: {serializer.is_valid()}")
if not serializer.is_valid():
    print(f"Errors: {serializer.errors}")
else:
    print("Success!")

# Test with longer password
test_data2 = {
    'email': 'test2@example.com',
    'password': 'test123456',
    'password_confirm': 'test123456',
    'first_name': 'Test',
    'last_name': 'User'
}

serializer2 = UserRegistrationSerializer(data=test_data2)
print(f"Is valid (longer password): {serializer2.is_valid()}")
if not serializer2.is_valid():
    print(f"Errors: {serializer2.errors}")
else:
    print("Success with longer password!")
