"""
Script to load Academy Portal demo data using Odoo ORM
Run this script from Odoo shell to populate courses
"""

import sys
import os

# Add Odoo to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))))

import odoo
from odoo import api, SUPERUSER_ID

# Configuration
DB_NAME = 'odoo19'

def load_demo_data():
    """Load demo data using Odoo ORM"""
    
    # Initialize Odoo
    odoo.tools.config.parse_config(['-c', 'odoo_conf/odoo.conf'])
    
    with odoo.api.Environment.manage():
        registry = odoo.registry(DB_NAME)
        with registry.cursor() as cr:
            env = api.Environment(cr, SUPERUSER_ID, {})
            
            print("\n=== Loading Academy Portal Demo Data ===\n")
            
            # Create instructors
            print("Creating instructor partners...")
            Partner = env['res.partner']
            
            instructors = []
            instructor_data = [
                ('Dr. John Smith', 'john.smith@academy.example.com', '+1-555-0101'),
                ('Prof. Sarah Johnson', 'sarah.johnson@academy.example.com', '+1-555-0102'),
                ('Michael Williams', 'michael.williams@academy.example.com', '+1-555-0103'),
            ]
            
            for name, email, phone in instructor_data:
                instructor = Partner.search([('email', '=', email)], limit=1)
                if not instructor:
                    instructor = Partner.create({
                        'name': name,
                        'email': email,
                        'phone': phone,
                        'is_company': False,
                    })
                    print(f"  Created: {name}")
                else:
                    print(f"  Found existing: {name}")
                instructors.append(instructor)
            
            print(f"\nInstructors ready: {len(instructors)} instructors\n")
            
            # Create courses
            print("Creating courses...")
            Course = env['academy.course']
            
            courses_data = [
                {
                    'name': 'PMP® Certification Training',
                    'sequence': 10,
                    'short_description': 'Prepare for the Project Management Professional certification exam',
                    'description': '''This comprehensive PMP® Certification Training course is designed to help you pass the PMP exam on your first attempt.

The course covers all knowledge areas from the PMBOK® Guide and includes:
- 35 PDUs required for PMP exam eligibility
- Practice exams and quizzes
- Real-world project scenarios
- Expert instructor support

Perfect for project managers looking to advance their careers with this globally recognized certification.''',
                    'duration': '6 weeks',
                    'level': 'intermediate',
                    'price': 2500.00,
                    'instructor_id': instructors[0].id,
                    'max_students': 30,
                    'state': 'published',
                    'website_published': True,
                    'start_date': '2025-02-01',
                    'end_date': '2025-03-15',
                },
                {
                    'name': 'Mastering Leadership Skills',
                    'sequence': 20,
                    'short_description': 'Learn essential skills to lead high-performing teams',
                    'description': '''Become an effective leader with our comprehensive leadership development program.

This course covers:
- Building and motivating teams
- Effective communication strategies
- Conflict resolution techniques
- Strategic thinking and decision making
- Change management

Suitable for managers, team leads, and aspiring leaders.''',
                    'duration': '4 weeks',
                    'level': 'intermediate',
                    'price': 3200.00,
                    'instructor_id': instructors[1].id,
                    'max_students': 25,
                    'state': 'published',
                    'website_published': True,
                    'start_date': '2025-01-20',
                    'end_date': '2025-02-17',
                },
                {
                    'name': 'Data Science Fundamentals',
                    'sequence': 30,
                    'short_description': 'Introduction to Python, Pandas, and Machine Learning',
                    'description': '''Start your journey in data science with this hands-on course covering the fundamentals.

Topics include:
- Python programming basics
- Data manipulation with Pandas and NumPy
- Data visualization with Matplotlib and Seaborn
- Introduction to Machine Learning algorithms
- Real-world data analysis projects

No prior programming experience required - we start from the basics!''',
                    'duration': '8 weeks',
                    'level': 'beginner',
                    'price': 4500.00,
                    'instructor_id': instructors[2].id,
                    'max_students': 40,
                    'state': 'published',
                    'website_published': True,
                    'start_date': '2025-01-25',
                    'end_date': '2025-03-20',
                },
                {
                    'name': 'Agile & Scrum Master Certification',
                    'sequence': 40,
                    'short_description': 'Master Agile methodologies and become a Certified Scrum Master',
                    'description': '''Learn to implement Agile and Scrum practices in your organization.

Course highlights:
- Agile principles and values
- Scrum framework and ceremonies
- Sprint planning and execution
- Product backlog management
- Prepare for CSM certification

Includes certification exam fee and study materials.''',
                    'duration': '3 weeks',
                    'level': 'intermediate',
                    'price': 2800.00,
                    'instructor_id': instructors[0].id,
                    'max_students': 35,
                    'state': 'published',
                    'website_published': True,
                    'start_date': '2025-01-30',
                    'end_date': '2025-02-20',
                },
                {
                    'name': 'Digital Marketing Mastery',
                    'sequence': 50,
                    'short_description': 'Comprehensive guide to modern digital marketing strategies',
                    'description': '''Transform your marketing skills with this comprehensive digital marketing course.

You'll learn:
- SEO and content marketing
- Social media marketing strategies
- Email marketing campaigns
- Google Ads and PPC advertising
- Analytics and performance tracking

Perfect for marketers, entrepreneurs, and business owners.''',
                    'duration': '5 weeks',
                    'level': 'beginner',
                    'price': 1800.00,
                    'instructor_id': instructors[1].id,
                    'max_students': 50,
                    'state': 'published',
                    'website_published': True,
                    'start_date': '2025-01-15',
                    'end_date': '2025-02-19',
                },
                {
                    'name': 'Cybersecurity Essentials',
                    'sequence': 60,
                    'short_description': 'Learn to protect systems and data from cyber threats',
                    'description': '''Build a strong foundation in cybersecurity with this comprehensive course.

Topics covered:
- Network security fundamentals
- Threat detection and response
- Encryption and cryptography
- Security best practices
- Incident response procedures
- Ethical hacking basics

Suitable for IT professionals and security enthusiasts.''',
                    'duration': '6 weeks',
                    'level': 'advanced',
                    'price': 3900.00,
                    'instructor_id': instructors[2].id,
                    'max_students': 20,
                    'state': 'published',
                    'website_published': True,
                    'start_date': '2025-02-10',
                    'end_date': '2025-03-24',
                },
                {
                    'name': 'Introduction to Professional Development',
                    'sequence': 5,
                    'short_description': 'Free introductory course to kickstart your learning journey',
                    'description': '''Start your professional development journey with this free introductory course.

Learn about:
- Career planning and goal setting
- Time management techniques
- Effective communication skills
- Building professional networks

This is a great starting point before enrolling in our specialized courses!''',
                    'duration': '1 week',
                    'level': 'beginner',
                    'price': 0.00,
                    'instructor_id': instructors[1].id,
                    'max_students': 0,
                    'state': 'published',
                    'website_published': True,
                    'start_date': '2025-01-10',
                    'end_date': '2025-01-17',
                },
            ]
            
            created_count = 0
            for course_data in courses_data:
                existing = Course.search([('name', '=', course_data['name'])], limit=1)
                if existing:
                    print(f"  Course '{course_data['name']}' already exists, skipping...")
                else:
                    Course.create(course_data)
                    created_count += 1
                    print(f"  Created: {course_data['name']}")
            
            print(f"\nCreated {created_count} new courses\n")
            
            # Commit changes
            cr.commit()
            
            print("=== Demo data loaded successfully! ===")
            print("\nNext steps:")
            print("1. Visit http://localhost:8069/academy")
            print("2. Check the website menu for 'Academy' link\n")

if __name__ == "__main__":
    load_demo_data()
