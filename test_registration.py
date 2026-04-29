import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.users.serializers import UserRegistrationSerializer

# Test the serializer
test_data = {
    'email': 'test@example.com',
    'password': 'test123456',
    'password_confirm': 'test123456',
    'first_name': 'Test',
    'last_name': 'User'
}

serializer = UserRegistrationSerializer(data=test_data)

if serializer.is_valid():
    print("✅ Serializer is valid!")
    print("Validated data:", serializer.validated_data)
else:
    print("❌ Serializer errors:")
    print(serializer.errors)

# Test with missing password_confirm
test_data_invalid = {
    'email': 'test2@example.com',
    'password': 'test123456',
    'first_name': 'Test',
    'last_name': 'User'
}

serializer2 = UserRegistrationSerializer(data=test_data_invalid)
if serializer2.is_valid():
    print("✅ Invalid serializer is valid (unexpected)")
else:
    print("❌ Invalid serializer errors (expected):")
    print(serializer2.errors)
