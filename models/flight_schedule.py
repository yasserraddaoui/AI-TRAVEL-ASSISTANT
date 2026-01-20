from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import datetime, timedelta

class FlightSchedule(models.Model):
    _name = 'flight.schedule'
    _description = 'Flight Schedule'
    _order = 'departure_datetime desc'

    name = fields.Char('Flight Number', required=True)
    
    # Relations
    aircraft_id = fields.Many2one('aircraft.aircraft', string='Aircraft', required=True)
    route_id = fields.Many2one('aircraft.route', string='Route', required=True)
    
    # Schedule
    departure_datetime = fields.Datetime('Departure Time', required=True)
    arrival_datetime = fields.Datetime('Arrival Time', required=True)
    
    # Status
    status = fields.Selection([
        ('scheduled', 'Scheduled'),
        ('boarding', 'Boarding'),
        ('departed', 'Departed'),
        ('in_flight', 'In Flight'),
        ('arrived', 'Arrived'),
        ('delayed', 'Delayed'),
        ('cancelled', 'Cancelled')
    ], string='Flight Status', default='scheduled')
    
    delay_minutes = fields.Integer('Delay (minutes)', default=0)
    
    # Passenger/Cargo Info
    passengers_booked = fields.Integer('Passengers Booked')
    cargo_weight = fields.Float('Cargo Weight (kg)')
    
    # Computed Fields
    flight_duration = fields.Float('Flight Duration (hours)', compute='_compute_duration', store=True)
    departure_airport = fields.Char('From', related='route_id.departure_airport', store=True)
    arrival_airport = fields.Char('To', related='route_id.arrival_airport', store=True)
    aircraft_name = fields.Char('Aircraft', related='aircraft_id.name', store=True)
    
    @api.depends('departure_datetime', 'arrival_datetime')
    def _compute_duration(self):
        for record in self:
            if record.departure_datetime and record.arrival_datetime:
                delta = record.arrival_datetime - record.departure_datetime
                record.flight_duration = delta.total_seconds() / 3600
            else:
                record.flight_duration = 0
    
    @api.constrains('departure_datetime', 'arrival_datetime')
    def _check_flight_times(self):
        for record in self:
            if record.departure_datetime >= record.arrival_datetime:
                raise ValidationError("Arrival time must be after departure time!")
    
    @api.onchange('route_id')
    def _onchange_route(self):
        if self.route_id and self.route_id.estimated_duration and self.departure_datetime:
            duration = timedelta(hours=self.route_id.estimated_duration)
            self.arrival_datetime = self.departure_datetime + duration