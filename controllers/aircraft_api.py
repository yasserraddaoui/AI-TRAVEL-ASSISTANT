from odoo import http, fields
from odoo.http import request
import json
import logging

_logger = logging.getLogger(__name__)

class AircraftAPI(http.Controller):
    
    @http.route('/aircraft/chat', type='http', auth='public', website=True)
    def chat_interface(self, **kwargs):
        """Web-based chat interface for aircraft queries"""
        return """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Aircraft Chat Assistant</title>
            <meta charset="utf-8">
            <style>
                body { font-family: Arial, sans-serif; margin: 20px; background: #f0f0f0; }
                .chat-container { max-width: 600px; margin: 0 auto; background: white; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
                .header { background: #007bff; color: white; padding: 20px; border-radius: 10px 10px 0 0; text-align: center; }
                .messages { height: 400px; overflow-y: auto; padding: 20px; }
                .message { margin-bottom: 15px; padding: 10px; border-radius: 5px; }
                .user { background: #007bff; color: white; margin-left: 20%; }
                .bot { background: #f8f9fa; border: 1px solid #dee2e6; }
                .input-area { padding: 20px; border-top: 1px solid #dee2e6; }
                .input-group { display: flex; gap: 10px; }
                input { flex: 1; padding: 10px; border: 1px solid #ddd; border-radius: 5px; }
                button { padding: 10px 20px; background: #007bff; color: white; border: none; border-radius: 5px; cursor: pointer; }
                button:hover { background: #0056b3; }
            </style>
        </head>
        <body>
            <div class="chat-container">
                <div class="header">
                    <h1>✈️ Aircraft Chat Assistant</h1>
                    <p>Ask me about aircraft and flights!</p>
                </div>
                <div class="messages" id="messages">
                    <div class="message bot">
                        👋 Hello! I can help you with aircraft information and flight routes.<br>
                        Try asking: "Search for aircraft Boeing 747" or "Find flights from Paris to London"
                    </div>
                </div>
                <div class="input-area">
                    <div class="input-group">
                        <input type="text" id="userInput" placeholder="Type your question..." onkeypress="handleKeyPress(event)">
                        <button onclick="sendMessage()">Send</button>
                    </div>
                </div>
            </div>

            <script>
                function handleKeyPress(event) {
                    if (event.key === 'Enter') {
                        sendMessage();
                    }
                }

                function addMessage(message, isUser = false) {
                    const messages = document.getElementById('messages');
                    const messageDiv = document.createElement('div');
                    messageDiv.className = `message ${isUser ? 'user' : 'bot'}`;
                    messageDiv.innerHTML = message.replace(/\\n/g, '<br>');
                    messages.appendChild(messageDiv);
                    messages.scrollTop = messages.scrollHeight;
                }

                async function sendMessage() {
                    const input = document.getElementById('userInput');
                    const message = input.value.trim();
                    
                    if (!message) return;
                    
                    addMessage(message, true);
                    input.value = '';
                    
                    try {
                        const response = await fetch('/api/aircraft/chat', {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({ message: message })
                        });
                        
                        const data = await response.json();
                        
                        if (data.error) {
                            addMessage('❌ ' + data.error);
                        } else {
                            addMessage(data.response);
                        }
                    } catch (error) {
                        addMessage('❌ Sorry, I encountered an error. Please try again.');
                        console.error('Error:', error);
                    }
                }
            </script>
        </body>
        </html>
        """
    
    @http.route('/api/aircraft/chat', type='json', auth='public', methods=['POST'], csrf=False)
    def chat_endpoint(self, message=None, **kwargs):
        """Chat endpoint to handle natural language queries"""
        if not message:
            return {'error': 'No message provided'}
        
        message = message.lower().strip()
        
        try:
            # Aircraft search
            if 'aircraft' in message or 'search' in message:
                words = message.split()
                aircraft_keywords = ['aircraft', 'search', 'for', 'find', 'look', 'up']
                aircraft_name = ' '.join([word for word in words if word not in aircraft_keywords])
                
                if aircraft_name:
                    result = self._search_aircraft_data(aircraft_name)
                    return {'response': result}
                else:
                    return {'error': 'Please specify which aircraft you want to search for'}
            
            # Route search
            elif 'flight' in message and ('from' in message and 'to' in message):
                parts = message.split()
                from_idx = parts.index('from')
                to_idx = parts.index('to')
                
                if from_idx < to_idx and from_idx + 1 < len(parts) and to_idx + 1 < len(parts):
                    from_city = parts[from_idx + 1]
                    to_city = parts[to_idx + 1]
                    
                    result = self._search_route_data(from_city, to_city)
                    return {'response': result}
                else:
                    return {'error': 'Please specify departure and arrival cities'}
            
            else:
                return {
                    'response': 'I can help you with aircraft information and flight routes. Try asking about a specific aircraft or flight route.'
                }
                
        except Exception as e:
            _logger.error(f"Chat error: {str(e)}")
            return {'error': 'Sorry, I encountered an error processing your request'}
    
    def _search_aircraft_data(self, aircraft_name):
        """Search aircraft and format response"""
        try:
            aircraft = request.env['aircraft.aircraft'].sudo().search([
                '|', ('name', 'ilike', aircraft_name),
                ('registration', 'ilike', aircraft_name)
            ], limit=1)
            
            if not aircraft:
                return f"Aircraft '{aircraft_name}' not found in our database."
            
            current_flights = request.env['flight.schedule'].sudo().search([
                ('aircraft_id', '=', aircraft.id),
                ('departure_datetime', '>=', fields.Datetime.now()),
                ('status', 'in', ['scheduled', 'boarding', 'departed', 'in_flight'])
            ], limit=3, order='departure_datetime asc')
            
            response = f"✈️ {aircraft.name} ({aircraft.registration})\n"
            response += f"Manufacturer: {aircraft.manufacturer}\n"
            response += f"Type: {aircraft.aircraft_type.title()}\n"
            response += f"Status: {aircraft.status.title()}\n"
            response += f"Max Speed: {aircraft.max_speed} km/h\n"
            response += f"Capacity: {aircraft.passenger_capacity} passengers\n"
            
            if current_flights:
                response += "\n🛫 Current & Upcoming Flights:\n"
                for flight in current_flights:
                    response += f"• {flight.name}: {flight.departure_airport} → {flight.arrival_airport}\n"
                    response += f"  Departure: {flight.departure_datetime.strftime('%Y-%m-%d %H:%M')}\n"
                    response += f"  Status: {flight.status.title()}\n"
            else:
                response += "\n📅 No upcoming flights scheduled"
            
            return response
            
        except Exception as e:
            _logger.error(f"Aircraft search error: {str(e)}")
            return "Error searching for aircraft information"
    
    def _search_route_data(self, from_city, to_city):
        """Search routes and format response"""
        try:
            routes = request.env['aircraft.route'].sudo().search([
                ('departure_city', 'ilike', from_city),
                ('arrival_city', 'ilike', to_city)
            ])
            
            if not routes:
                return f"No routes found from {from_city} to {to_city}"
            
            flights = request.env['flight.schedule'].sudo().search([
                ('route_id', 'in', routes.ids),
                ('departure_datetime', '>=', fields.Datetime.now())
            ], order='departure_datetime asc', limit=5)
            
            response = f"🛫 {from_city.title()} → {to_city.title()}\n"
            response += f"Found {len(flights)} upcoming flights\n"
            
            if flights:
                for flight in flights:
                    response += f"\nFlight {flight.name}\n"
                    response += f"Aircraft: {flight.aircraft_name}\n"
                    response += f"Departure: {flight.departure_datetime.strftime('%Y-%m-%d %H:%M')}\n"
                    response += f"Arrival: {flight.arrival_datetime.strftime('%Y-%m-%d %H:%M')}\n"
                    response += f"Status: {flight.status.title()}\n"
            else:
                response += "\nNo scheduled flights found for this route"
            
            return response
            
        except Exception as e:
            _logger.error(f"Route search error: {str(e)}")
            return "Error searching for route information"
    
    def _search_flight_status(self, flight_number):
        """Search flight status and format response"""
        try:
            flight = request.env['flight.schedule'].sudo().search([
                ('name', 'ilike', flight_number)
            ], limit=1)
            
            if not flight:
                return f"❌ Flight '{flight_number}' not found"
            
            response = f"""
            <div class="success">
                <strong>✈️ Flight {flight.name}</strong><br>
                Aircraft: {flight.aircraft_name}<br>
                Route: {flight.departure_airport} → {flight.arrival_airport}<br>
                Departure: {flight.departure_datetime.strftime('%Y-%m-%d %H:%M')}<br>
                Arrival: {flight.arrival_datetime.strftime('%Y-%m-%d %H:%M')}<br>
                Duration: {flight.flight_duration:.1f} hours<br>
                Status: {flight.status.title()}<br>
                Passengers: {flight.passengers_booked}<br>
                Available Seats: {flight.aircraft_id.passenger_capacity - flight.passengers_booked}
            </div>
            """
            
            return response
            
        except Exception as e:
            _logger.error(f"Flight status error: {str(e)}")
            return "❌ Error searching for flight status"
    
    @http.route('/api/aircraft/search', type='http', auth='public', methods=['GET'], csrf=False)
    def search_aircraft(self, name=None, **kwargs):
        """API endpoint to search aircraft by name"""
        if not name:
            return json.dumps({'error': 'Aircraft name is required'})
        
        try:
            aircraft = request.env['aircraft.aircraft'].sudo().search([
                '|', ('name', 'ilike', name),
                ('registration', 'ilike', name)
            ], limit=1)
            
            if not aircraft:
                return json.dumps({'error': f'Aircraft "{name}" not found'})
            
            # Get current and upcoming flights
            current_flights = request.env['flight.schedule'].sudo().search([
                ('aircraft_id', '=', aircraft.id),
                ('departure_datetime', '>=', fields.Datetime.now()),
                ('status', 'in', ['scheduled', 'boarding', 'departed', 'in_flight'])
            ], limit=5, order='departure_datetime asc')
            
            flight_data = []
            for flight in current_flights:
                flight_data.append({
                    'flight_number': flight.name,
                    'from': flight.departure_airport,
                    'to': flight.arrival_airport,
                    'departure': flight.departure_datetime.strftime('%Y-%m-%d %H:%M'),
                    'arrival': flight.arrival_datetime.strftime('%Y-%m-%d %H:%M'),
                    'status': flight.status,
                    'passengers': flight.passengers_booked
                })
            
            result = {
                'aircraft': {
                    'name': aircraft.name,
                    'registration': aircraft.registration,
                    'manufacturer': aircraft.manufacturer,
                    'type': aircraft.aircraft_type,
                    'max_speed': aircraft.max_speed,
                    'range': aircraft.range_km,
                    'passenger_capacity': aircraft.passenger_capacity,
                    'status': aircraft.status
                },
                'current_flights': flight_data,
                'total_flights': aircraft.total_flights
            }
            
            return json.dumps(result, indent=2)
            
        except Exception as e:
            _logger.error(f"Aircraft search API error: {str(e)}")
            return json.dumps({'error': 'Internal server error'})
    
    @http.route('/api/flights/route', type='http', auth='public', methods=['GET'], csrf=False)
    def get_route_flights(self, from_city=None, to_city=None, **kwargs):
        """Get flights between two cities"""
        if not from_city or not to_city:
            return json.dumps({'error': 'Both from_city and to_city are required'})
        
        try:
            routes = request.env['aircraft.route'].sudo().search([
                ('departure_city', 'ilike', from_city),
                ('arrival_city', 'ilike', to_city)
            ])
            
            if not routes:
                return json.dumps({'error': f'No routes found from {from_city} to {to_city}'})
            
            flights = request.env['flight.schedule'].sudo().search([
                ('route_id', 'in', routes.ids),
                ('departure_datetime', '>=', fields.Datetime.now())
            ], order='departure_datetime asc')
            
            flight_list = []
            for flight in flights:
                flight_list.append({
                    'flight_number': flight.name,
                    'aircraft': flight.aircraft_name,
                    'departure': flight.departure_datetime.strftime('%Y-%m-%d %H:%M'),
                    'arrival': flight.arrival_datetime.strftime('%Y-%m-%d %H:%M'),
                    'duration': f"{flight.flight_duration:.1f} hours",
                    'status': flight.status,
                    'available_seats': flight.aircraft_id.passenger_capacity - flight.passengers_booked
                })
            
            return json.dumps({
                'route': f"{from_city} → {to_city}",
                'flights': flight_list
            }, indent=2)
            
        except Exception as e:
            _logger.error(f"Route search API error: {str(e)}")
            return json.dumps({'error': 'Internal server error'})
