import os
import django
import json

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.test import Client
from apps.users.serializers import UserRegistrationSerializer

print("=== Testing API Registration ===")

# Create a test client
client = Client()

# Test data
test_data = {
    'email': 'apitest@example.com',
    'password': 'test123456',
    'password_confirm': 'test123456',
    'first_name': 'API',
    'last_name': 'Test'
}

# Test the API endpoint
try:
    response = client.post('/api/auth/register/', 
                         data=json.dumps(test_data),
                         content_type='application/json')
    
    print(f"Status Code: {response.status_code}")
    print(f"Response Content: {response.content.decode()}")
    
    if response.status_code == 201:
        print("✅ API Registration successful!")
    else:
        print("❌ API Registration failed")
        
except Exception as e:
    print(f"❌ API test failed: {e}")

# Test serializer directly
print("\n=== Testing Serializer Directly ===")
try:
    serializer = UserRegistrationSerializer(data=test_data)
    if serializer.is_valid():
        print("✅ Serializer validation passed")
        print(f"Validated data keys: {list(serializer.validated_data.keys())}")
    else:
        print("❌ Serializer validation failed")
        print(f"Errors: {serializer.errors}")
except Exception as e:
    print(f"❌ Serializer test failed: {e}")

print("\n=== Test Complete ===")
