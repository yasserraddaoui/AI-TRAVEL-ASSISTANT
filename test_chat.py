#!/usr/bin/env python3
"""
Test script for Aircraft Chat System
"""

import requests
import json

def test_chat_api():
    """Test the chat API endpoints"""
    base_url = "http://localhost:8069"
    
    print("🧪 Testing Aircraft Chat System")
    print("=" * 50)
    
    # Test 1: Aircraft search
    print("\n1. Testing aircraft search...")
    try:
        response = requests.post(f"{base_url}/api/aircraft/chat", 
                               json={"message": "Search for aircraft Boeing 747"})
        if response.status_code == 200:
            data = response.json()
            print("✅ Aircraft search API working")
            print(f"Response: {data.get('response', 'No response')[:100]}...")
        else:
            print(f"❌ Aircraft search failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Aircraft search error: {e}")
    
    # Test 2: Route search
    print("\n2. Testing route search...")
    try:
        response = requests.post(f"{base_url}/api/aircraft/chat", 
                               json={"message": "Find flights from Paris to London"})
        if response.status_code == 200:
            data = response.json()
            print("✅ Route search API working")
            print(f"Response: {data.get('response', 'No response')[:100]}...")
        else:
            print(f"❌ Route search failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Route search error: {e}")
    
    # Test 3: Invalid query
    print("\n3. Testing invalid query...")
    try:
        response = requests.post(f"{base_url}/api/aircraft/chat", 
                               json={"message": "Hello world"})
        if response.status_code == 200:
            data = response.json()
            print("✅ Invalid query handling working")
            print(f"Response: {data.get('response', 'No response')[:100]}...")
        else:
            print(f"❌ Invalid query failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Invalid query error: {e}")
    
    # Test 4: Web interface
    print("\n4. Testing web interface...")
    try:
        response = requests.get(f"{base_url}/aircraft/chat")
        if response.status_code == 200:
            print("✅ Web chat interface accessible")
            print("🌐 Open http://localhost:8069/aircraft/chat in your browser")
        else:
            print(f"❌ Web interface failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Web interface error: {e}")
    
    print("\n" + "=" * 50)
    print("🎯 Test completed!")
    print("\nTo use the chat system:")
    print("1. Start your Odoo server")
    print("2. Open http://localhost:8069/aircraft/chat")
    print("3. Ask questions like:")
    print("   - 'Search for aircraft Boeing 747'")
    print("   - 'Find flights from Paris to London'")

if __name__ == "__main__":
    test_chat_api()
