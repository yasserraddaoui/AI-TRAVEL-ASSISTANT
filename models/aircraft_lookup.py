import requests
import json
import sys

class AircraftLookup:
    def __init__(self, base_url="http://localhost:8069"):
        self.base_url = base_url
    
    def search_aircraft(self, aircraft_name):
        """Search for aircraft details"""
        try:
            response = requests.get(f"{self.base_url}/api/aircraft/search", 
                                  params={'name': aircraft_name})
            
            if response.status_code == 200:
                data = response.json()
                if 'error' in data:
                    print(f"❌ {data['error']}")
                    return None
                return data
            else:
                print(f"❌ API Error: {response.status_code}")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Connection Error: {e}")
            return None
    
    def search_route(self, from_city, to_city):
        """Search for flights between cities"""
        try:
            response = requests.get(f"{self.base_url}/api/flights/route", 
                                  params={'from_city': from_city, 'to_city': to_city})
            
            if response.status_code == 200:
                data = response.json()
                if 'error' in data:
                    print(f"❌ {data['error']}")
                    return None
                return data
            else:
                print(f"❌ API Error: {response.status_code}")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Connection Error: {e}")
            return None
    
    def display_aircraft_info(self, data):
        """Display aircraft information in a nice format"""
        aircraft = data['aircraft']
        
        print(f"\n✈️  {aircraft['name']} ({aircraft['registration']})")
        print("=" * 50)
        print(f"Manufacturer: {aircraft['manufacturer']}")
        print(f"Type: {aircraft['type'].title()}")
        print(f"Status: {aircraft['status'].title()}")
        print(f"Max Speed: {aircraft['max_speed']} km/h")
        print(f"Range: {aircraft['range']} km")
        print(f"Capacity: {aircraft['passenger_capacity']} passengers")
        
        if data['current_flights']:
            print(f"\n🛫 Current & Upcoming Flights:")
            print("-" * 30)
            for flight in data['current_flights']:
                print(f"{flight['flight_number']}: {flight['from']} → {flight['to']}")
                print(f"   Departure: {flight['departure']}")
                print(f"   Arrival: {flight['arrival']}")
                print(f"   Status: {flight['status'].title()}")
                print(f"   Passengers: {flight['passengers']}")
                print()
        else:
            print("\n📅 No upcoming flights scheduled")
    
    def display_route_info(self, data):
        """Display route flight information"""
        print(f"\n🛫 {data['route']}")
        print("=" * 50)
        
        if data['flights']:
            for flight in data['flights']:
                print(f"Flight {flight['flight_number']} - {flight['aircraft']}")
                print(f"   Departure: {flight['departure']}")
                print(f"   Arrival: {flight['arrival']}")
                print(f"   Duration: {flight['duration']}")
                print(f"   Status: {flight['status'].title()}")
                print(f"   Available Seats: {flight['available_seats']}")
                print()
        else:
            print("No flights found for this route")

def main():
    lookup = AircraftLookup()
    
    print("🤖 AI Aircraft Lookup System")
    print("Commands: 'aircraft <name>', 'route <from> <to>', 'quit'")
    print("Example: aircraft Boeing 747")
    print("Example: route Paris London")
    
    while True:
        try:
            command = input("\n> ").strip().lower()
            
            if command == 'quit' or command == 'exit':
                print("👋 Goodbye!")
                break
            
            parts = command.split()
            if len(parts) < 2:
                print("❌ Please provide a valid command")
                continue
            
            if parts[0] == 'aircraft':
                aircraft_name = ' '.join(parts[1:])
                print(f"🔍 Searching for aircraft: {aircraft_name}")
                
                data = lookup.search_aircraft(aircraft_name)
                if data:
                    lookup.display_aircraft_info(data)
            
            elif parts[0] == 'route':
                if len(parts) < 3:
                    print("❌ Please provide both departure and arrival cities")
                    continue
                
                from_city = parts[1]
                to_city = ' '.join(parts[2:])
                print(f"🔍 Searching flights from {from_city} to {to_city}")
                
                data = lookup.search_route(from_city, to_city)
                if data:
                    lookup.display_route_info(data)
            
            else:
                print("❌ Unknown command. Use 'aircraft <name>' or 'route <from> <to>'")
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
