from odoo import models, fields

class AcademicAttachment(models.Model):
    _name = 'academic.attachment'
    _description = 'Assignment Attachment'

    name = fields.Char(string="Name", required=True)
    file = fields.Binary(string="File")
    file_name = fields.Char(string="Filename")
    assignment_id = fields.Many2one('academic.assignment', string="Assignment")
