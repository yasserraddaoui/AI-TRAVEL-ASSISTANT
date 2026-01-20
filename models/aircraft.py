from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Aircraft(models.Model):
    _name = 'aircraft.aircraft'
    _description = 'Aircraft Information'
    _rec_name = 'display_name'

    # Basic Info
    name = fields.Char('Aircraft Model', required=True)
    registration = fields.Char('Registration Number', required=True)
    manufacturer = fields.Char('Manufacturer', required=True)
    aircraft_type = fields.Selection([
        ('commercial', 'Commercial Airliner'),
        ('cargo', 'Cargo Aircraft'),
        ('private', 'Private Jet'),
        ('military', 'Military Aircraft'),
        ('helicopter', 'Helicopter'),
        ('general', 'General Aviation')
    ], string='Type', required=True)

    # Technical Specifications
    max_speed = fields.Float('Max Speed (km/h)')
    cruise_speed = fields.Float('Cruise Speed (km/h)')
    range_km = fields.Float('Range (km)')
    max_altitude = fields.Float('Max Altitude (ft)')
    length = fields.Float('Length (m)')
    wingspan = fields.Float('Wingspan (m)')
    height = fields.Float('Height (m)')

    # Capacity
    passenger_capacity = fields.Integer('Passenger Capacity')
    cargo_capacity = fields.Float('Cargo Capacity (kg)')
    fuel_capacity = fields.Float('Fuel Capacity (L)')

    # Engine Info
    engine_count = fields.Integer('Number of Engines')
    engine_type = fields.Selection([
        ('piston', 'Piston'),
        ('turboprop', 'Turboprop'),
        ('turbojet', 'Turbojet'),
        ('turbofan', 'Turbofan'),
        ('electric', 'Electric')
    ], string='Engine Type')

    # Operational Info
    first_flight = fields.Date('First Flight Date')
    status = fields.Selection([
        ('active', 'Active'),
        ('maintenance', 'Under Maintenance'),
        ('retired', 'Retired'),
        ('grounded', 'Grounded')
    ], string='Status', default='active')

    # Relations
    flight_schedule_ids = fields.One2many('flight.schedule', 'aircraft_id', string='Flight Schedules')

    # Computed fields
    display_name = fields.Char('Display Name', compute='_compute_display_name', store=True)
    total_flights = fields.Integer('Total Flights', compute='_compute_flight_stats')

    @api.depends('name', 'registration')
    def _compute_display_name(self):
        for record in self:
            record.display_name = f"{record.name} ({record.registration})"

    @api.depends('flight_schedule_ids')
    def _compute_flight_stats(self):
        for record in self:
            record.total_flights = len(record.flight_schedule_ids)

    @api.constrains('registration')
    def _check_registration_unique(self):
        for record in self:
            if self.search_count([('registration', '=', record.registration), ('id', '!=', record.id)]) > 0:
                raise ValidationError(f"Registration number {record.registration} already exists!")


