import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.core.management import execute_from_command_line
from apps.users.models import User
from apps.users.serializers import UserRegistrationSerializer

print("=== Testing User Registration ===")

# Test 1: Check if we can create a user directly
try:
    user = User.objects.create_user(
        email='direct@example.com',
        password='test123456',
        first_name='Direct',
        last_name='Test'
    )
    print("✅ Direct user creation successful")
    user.delete()
except Exception as e:
    print(f"❌ Direct user creation failed: {e}")

# Test 2: Test serializer with minimal data
test_data = {
    'email': 'serializer@example.com',
    'password': 'test123456',
    'password_confirm': 'test123456',
    'first_name': 'Serializer',
    'last_name': 'Test'
}

try:
    serializer = UserRegistrationSerializer(data=test_data)
    is_valid = serializer.is_valid()
    print(f"✅ Serializer validation: {is_valid}")
    if not is_valid:
        print(f"❌ Serializer errors: {serializer.errors}")
    else:
        print("✅ Serializer data is valid")
        # Don't actually save to avoid duplicates
except Exception as e:
    print(f"❌ Serializer test failed: {e}")

# Test 3: Check existing users
print(f"Current user count: {User.objects.count()}")
for user in User.objects.all():
    print(f"  - {user.email}")

print("=== Test Complete ===")
