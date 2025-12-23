# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models


class AcademyCourse(models.Model):
    _name = 'academy.course'
    _description = 'Academy Course'
    _order = 'sequence, name'

    name = fields.Char(string='Course Name', required=True, translate=True)
    sequence = fields.Integer(string='Sequence', default=10)
    active = fields.Boolean(string='Active', default=True)
    description = fields.Text(string='Description', translate=True)
    short_description = fields.Char(string='Short Description', translate=True)
    
    # Course Details
    duration = fields.Char(string='Duration', help='e.g., 6 weeks, 3 months')
    level = fields.Selection([
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ], string='Level', default='beginner')
    
    # Pricing
    price = fields.Float(string='Price', digits='Product Price')
    currency_id = fields.Many2one('res.currency', string='Currency', 
                                   default=lambda self: self.env.company.currency_id)
    
    # Media
    image_1920 = fields.Image(string='Image', max_width=1920, max_height=1920)
    image_512 = fields.Image(string='Image 512', related='image_1920', max_width=512, max_height=512, store=True)
    image_256 = fields.Image(string='Image 256', related='image_1920', max_width=256, max_height=256, store=True)
    image_128 = fields.Image(string='Image 128', related='image_1920', max_width=128, max_height=128, store=True)
    
    # Instructor
    instructor_id = fields.Many2one('res.partner', string='Instructor', 
                                     domain=[('is_company', '=', False)])
    instructor_name = fields.Char(related='instructor_id.name', string='Instructor Name', readonly=True)
    
    # Enrollment
    max_students = fields.Integer(string='Maximum Students', default=0, 
                                   help='0 means unlimited')
    enrolled_count = fields.Integer(string='Enrolled Students', compute='_compute_enrolled_count', store=True)
    is_full = fields.Boolean(string='Is Full', compute='_compute_is_full', store=True)
    
    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    ], string='Status', default='draft', required=True)
    
    # Dates
    start_date = fields.Date(string='Start Date')
    end_date = fields.Date(string='End Date')
    
    # Website
    website_published = fields.Boolean(string='Visible on Website', default=True)
    website_url = fields.Char(string='Website URL', compute='_compute_website_url')
    
    @api.depends('max_students', 'enrolled_count')
    def _compute_is_full(self):
        for course in self:
            if course.max_students > 0:
                course.is_full = course.enrolled_count >= course.max_students
            else:
                course.is_full = False
    
    @api.depends()
    def _compute_enrolled_count(self):
        # Placeholder for future enrollment tracking
        for course in self:
            course.enrolled_count = 0
    
    def _compute_website_url(self):
        for course in self:
            course.website_url = f'/academy/course/{course.id}'
    
    def action_publish(self):
        """Publish the course."""
        self.write({'state': 'published', 'website_published': True})
    
    def action_unpublish(self):
        """Unpublish the course."""
        self.write({'website_published': False})
    
    def action_archive_course(self):
        """Archive the course."""
        self.write({'state': 'archived', 'website_published': False})
