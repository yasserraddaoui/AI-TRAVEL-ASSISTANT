# Aircraft Management System with Chat Interface

This Odoo module provides a comprehensive aircraft management system with an AI-powered chat interface for querying flight information.

## Features

- **Aircraft Database**: Store and manage aircraft specifications
- **Route Management**: Define flight routes between airports
- **Flight Scheduling**: Schedule and track flights
- **AI Chat Interface**: Natural language queries about aircraft and flights

## Chat Interface

The system includes a web-based chat interface that allows users to ask questions about:

- Aircraft information (search by name or registration)
- Flight routes between cities
- Flight status and schedules

### How to Use the Chat

1. **Start your Odoo server**
2. **Open the chat interface**: Navigate to `http://localhost:8069/aircraft/chat`
3. **Ask questions** like:
   - "Search for aircraft Boeing 747"
   - "Find flights from Paris to London"
   - "What's the status of flight ABC123"

### Example Queries

```
User: Search for aircraft Boeing 747
Bot: ✈️ Boeing 747 (N747BA)
     Manufacturer: Boeing
     Type: Commercial Airliner
     Status: Active
     Max Speed: 920 km/h
     Capacity: 400 passengers
     
     🛫 Current & Upcoming Flights:
     • FL001: LAX → JFK
       Departure: 2024-01-15 10:30
       Status: Scheduled

User: Find flights from Paris to London
Bot: 🛫 Paris → London
     Found 3 upcoming flights
     
     Flight FL002
     Aircraft: Airbus A320
     Departure: 2024-01-15 14:00
     Arrival: 2024-01-15 15:30
     Status: Scheduled
```

## Installation

1. **Install the module** in Odoo
2. **Add demo data** (optional) for testing
3. **Access the chat interface** at `/aircraft/chat`

## API Endpoints

The system provides REST API endpoints:

- `POST /api/aircraft/chat` - Chat interface for natural language queries
- `GET /api/aircraft/search?name=<aircraft_name>` - Search aircraft by name
- `GET /api/flights/route?from_city=<city>&to_city=<city>` - Search flights by route

## Testing

Run the test script to verify functionality:

```bash
python test_chat.py
```

## Troubleshooting

### Common Issues

1. **Chat not responding**: 
   - Check if Odoo server is running
   - Verify the module is installed
   - Check browser console for JavaScript errors

2. **No data returned**:
   - Ensure demo data is loaded
   - Check if aircraft/route data exists in the database

3. **API errors**:
   - Verify the `requests` library is installed
   - Check Odoo logs for Python errors

### Error Messages

- `"Aircraft not found"` - The aircraft doesn't exist in the database
- `"No routes found"` - No routes exist between the specified cities
- `"Connection Error"` - Odoo server is not running or not accessible

## Development

The chat system consists of:

- `controllers/aircraft_api.py` - API endpoints and chat logic
- `models/aircraft_lookup.py` - Aircraft lookup functionality
- Web interface - HTML/CSS/JavaScript chat UI

## Support

For issues or questions, check the Odoo logs or run the test script to diagnose problems.
