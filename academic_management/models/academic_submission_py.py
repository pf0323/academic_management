# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import datetime

class AcademicSubmission(models.Model):
    _name = 'academic.submission'
    _description = 'Student Submission'

    assignment_id = fields.Many2one('academic.assignment', string="Assignment", required=True)
    student_id = fields.Many2one('res.partner', string="Student", required=True)
    submission_date = fields.Datetime(string="Submission Date", default=lambda self: fields.Datetime.now())
    file = fields.Binary(string="File")
    file_name = fields.Char(string="Filename")
    note = fields.Text(string="Note")

    grade = fields.Float(string="Grade")
    graded_by = fields.Many2one('res.users', string="Graded By")
    grade_date = fields.Datetime(string="Grade Date")
    
    state = fields.Selection([
        ('submitted', 'Submitted'),
        ('graded', 'Graded'),
    ], default='submitted')

    def action_grade(self):
        self.state = 'graded'
        self.grade_date = datetime.now()
        self.graded_by = self.env.user
