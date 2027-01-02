
from odoo import models, fields


class PetOwner(models.Model):
    _name = 'pashumitra.owner'
    _description = 'Pet Owner'
    _rec_name = 'name'

    name = fields.Char(string='Owner Name', required=True)
    phone = fields.Char(string='Phone Number')
    email = fields.Char(string='Email')
    address = fields.Text(string='Address')

    pet_ids = fields.One2many(
        'pashumitra.pet',
        'owner_id',
        string='Pets'
    )


class Pet(models.Model):
    _name = 'pashumitra.pet'
    _description = 'Pet Profile'
    _rec_name = 'name'
    _order = 'name'

    name = fields.Char(string='Pet Name', required=True)

    owner_id = fields.Many2one(
        'pashumitra.owner',
        string='Pet Owner',
        required=True,
        ondelete='restrict'
    )

    species = fields.Selection([
        ('dog', 'Dog'),
        ('cat', 'Cat'),
        ('bird', 'Bird'),
        ('other', 'Other'),
    ], string='Species', required=True)

    breed = fields.Char(string='Breed')
    age = fields.Integer(string='Age (Years)')
    weight = fields.Float(string='Weight (kg)')
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
    ], string='Gender')

    allergies = fields.Text(string='Allergies')
    temperament = fields.Selection([
        ('friendly', 'Friendly'),
        ('calm', 'Calm'),
        ('aggressive', 'Aggressive'),
        ('shy', 'Shy'),
    ], string='Temperament')

    medical_notes = fields.Text(string='Medical Notes')
    active = fields.Boolean(default=True)
