from odoo import models, fields, api

class AcademicAssignment(models.Model):
    _name = 'academic.assignment'
    _description = 'Academic Assignment'

    name = fields.Char(string="Title", required=True)
    description = fields.Text(string="Description")
    teacher_id = fields.Many2one('res.users', string="Teacher")
    deadline = fields.Date(string="Deadline")
    state = fields.Selection([
        ('draft', 'Draft'),
        ('assigned', 'Assigned'),
        ('closed', 'Closed'),
    ], default='draft')
    
    student_ids = fields.Many2many('res.partner', string="Students")
    attachment_ids = fields.One2many('academic.attachment', 'assignment_id', string="Attachments")
    submission_ids = fields.One2many('academic.submission', 'assignment_id', string="Submissions")

    submission_count = fields.Integer(string="Submissions", compute="_compute_submission_count")

    @api.depends('submission_ids')
    def _compute_submission_count(self):
        for record in self:
            record.submission_count = len(record.submission_ids)

    def action_assign(self):
        self.state = 'assigned'

    def action_close(self):
        self.state = 'closed'

    def action_reopen(self):
        self.state = 'draft'
