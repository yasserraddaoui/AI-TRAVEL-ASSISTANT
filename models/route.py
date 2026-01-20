from odoo import models, fields, api

class AirportRoute(models.Model):
    _name = 'aircraft.route'
    _description = 'Flight Route'
    _rec_name = 'route_code'

    route_code = fields.Char('Route Code', required=True, help="e.g., LAX-JFK")
    name = fields.Char('Route Name', required=True)
    
    # Departure Airport
    departure_airport = fields.Char('Departure Airport', required=True)
    departure_city = fields.Char('Departure City', required=True)
    departure_country = fields.Char('Departure Country', required=True)
    departure_iata = fields.Char('Departure IATA Code', size=3, help="3-letter airport code")
    departure_icao = fields.Char('Departure ICAO Code', size=4, help="4-letter airport code")
    
    # Arrival Airport
    arrival_airport = fields.Char('Arrival Airport', required=True)
    arrival_city = fields.Char('Arrival City', required=True)
    arrival_country = fields.Char('Arrival Country', required=True)
    arrival_iata = fields.Char('Arrival IATA Code', size=3)
    arrival_icao = fields.Char('Arrival ICAO Code', size=4)
    
    # Route Details
    distance_km = fields.Float('Distance (km)')
    estimated_duration = fields.Float('Estimated Duration (hours)')
    timezone_departure = fields.Char('Departure Timezone')
    timezone_arrival = fields.Char('Arrival Timezone')
    
    # Relations
    flight_schedule_ids = fields.One2many('flight.schedule', 'route_id', string='Scheduled Flights')
    
    # Computed
    total_scheduled_flights = fields.Integer('Total Scheduled Flights', compute='_compute_flight_count')
    
    @api.depends('flight_schedule_ids')
    def _compute_flight_count(self):
        for record in self:
            record.total_scheduled_flights = len(record.flight_schedule_ids)
    
    @api.model
    def create(self, vals):
        if 'route_code' not in vals and vals.get('departure_iata') and vals.get('arrival_iata'):
            vals['route_code'] = f"{vals['departure_iata']}-{vals['arrival_iata']}"
        return super().create(vals)
