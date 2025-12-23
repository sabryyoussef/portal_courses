# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import http
from odoo.http import request


class AcademyPortal(http.Controller):

    @http.route(['/academy'], type='http', auth="public", website=True)
    def index(self, **kw):
        """Render the Academy Homepage with featured courses."""
        # Get published courses for homepage (limit to 6 featured)
        courses = request.env['academy.course'].sudo().search([
            ('website_published', '=', True),
            ('state', '=', 'published')
        ], limit=6, order='sequence, id desc')
        
        values = {
            'main_object': request.website.get_current_website(),
            'courses': courses,
        }
        return request.render("academy_portal.homepage_template", values)

    @http.route(['/academy/courses'], type='http', auth="public", website=True)
    def courses(self, **kw):
        """Render the Courses List with all published courses."""
        # Get all published courses
        courses = request.env['academy.course'].sudo().search([
            ('website_published', '=', True),
            ('state', '=', 'published')
        ], order='sequence, name')
        
        values = {
            'courses': courses,
        }
        return request.render("academy_portal.course_list_template", values)
    
    @http.route(['/academy/course/<int:course_id>'], type='http', auth="public", website=True)
    def course_detail(self, course_id, **kw):
        """Render individual course detail page."""
        course = request.env['academy.course'].sudo().browse(course_id)
        
        if not course.exists() or not course.website_published:
            return request.not_found()
        
        values = {
            'course': course,
            'main_object': course,
        }
        return request.render("academy_portal.course_detail_template", values)
