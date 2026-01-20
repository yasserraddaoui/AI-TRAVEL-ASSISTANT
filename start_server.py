#!/usr/bin/env python3
"""
Start Odoo server for Aircraft Management System
"""

import os
import sys
import subprocess
import time

def start_odoo_server():
    """Start Odoo server with the aircraft management module"""
    
    print("🚀 Starting Odoo Server for Aircraft Management System")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not os.path.exists('__manifest__.py'):
        print("❌ Error: Please run this script from the aircraft_management module directory")
        return False
    
    # Odoo server command
    odoo_cmd = [
        'python', '-m', 'odoo',
        '--addons-path=.',
        '--database=aircraft_test',
        '--db_host=localhost',
        '--db_port=5432',
        '--db_user=odoo',
        '--db_password=odoo',
        '--http-port=8069',
        '--log-level=info',
        '--dev=all'
    ]
    
    print("📋 Starting Odoo with command:")
    print(" ".join(odoo_cmd))
    print("\n⏳ Starting server...")
    
    try:
        # Start the server
        process = subprocess.Popen(odoo_cmd, 
                                 stdout=subprocess.PIPE, 
                                 stderr=subprocess.PIPE,
                                 text=True)
        
        print("✅ Odoo server started!")
        print("🌐 Access the system at: http://localhost:8069")
        print("💬 Chat interface at: http://localhost:8069/aircraft/chat")
        print("\n📝 To install the module:")
        print("1. Go to http://localhost:8069")
        print("2. Create a new database or use existing one")
        print("3. Go to Apps > Search 'Aircraft Management'")
        print("4. Install the module")
        print("5. Access the chat interface")
        
        print("\n⏹️  Press Ctrl+C to stop the server")
        
        # Wait for the process
        process.wait()
        
    except KeyboardInterrupt:
        print("\n🛑 Stopping Odoo server...")
        process.terminate()
        print("✅ Server stopped")
        
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        return False
    
    return True

def check_dependencies():
    """Check if required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    try:
        import odoo
        print("✅ Odoo is available")
    except ImportError:
        print("❌ Odoo not found. Please install Odoo first.")
        print("   You can install it with: pip install odoo")
        return False
    
    try:
        import requests
        print("✅ Requests library is available")
    except ImportError:
        print("❌ Requests library not found. Installing...")
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'requests'])
            print("✅ Requests library installed")
        except Exception as e:
            print(f"❌ Failed to install requests: {e}")
            return False
    
    return True

if __name__ == "__main__":
    print("✈️ Aircraft Management System - Server Startup")
    print("=" * 60)
    
    if check_dependencies():
        start_odoo_server()
    else:
        print("❌ Dependencies check failed. Please install required packages.")
        sys.exit(1)
