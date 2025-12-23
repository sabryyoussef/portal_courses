"""
Script to load Academy Portal demo data directly into PostgreSQL database
Run this script to populate the academy.course table with demo data
"""

import psycopg2
from datetime import datetime

# Database configuration - Update these values to match your Odoo configuration
DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'odoo19',  # Change to your database name
    'user': 'odoo19',      # Change to your PostgreSQL user
    'password': 'odoo19'   # Change to your PostgreSQL password
}

def get_or_create_instructors(cursor):
    """Create instructor partners and return their IDs"""
    instructors = []
    
    instructor_data = [
        ('Dr. John Smith', 'john.smith@academy.example.com', '+1-555-0101'),
        ('Prof. Sarah Johnson', 'sarah.johnson@academy.example.com', '+1-555-0102'),
        ('Michael Williams', 'michael.williams@academy.example.com', '+1-555-0103'),
    ]
    
    for name, email, phone in instructor_data:
        # Check if instructor exists
        cursor.execute("""
            SELECT id FROM res_partner 
            WHERE email = %s AND is_company = FALSE
        """, (email,))
        
        result = cursor.fetchone()
        if result:
            instructors.append(result[0])
        else:
            # Create instructor
            cursor.execute("""
                INSERT INTO res_partner (
                    name, email, phone, is_company, active, 
                    autopost_bills, create_date, write_date
                )
                VALUES (%s, %s, %s, FALSE, TRUE, 'no', NOW(), NOW())
                RETURNING id
            """, (name, email, phone))
            instructors.append(cursor.fetchone()[0])
    
    return instructors

def create_courses(cursor, instructor_ids):
    """Create academy courses"""
    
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
            'instructor_id': instructor_ids[0],
            'max_students': 30,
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
            'instructor_id': instructor_ids[1],
            'max_students': 25,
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
            'instructor_id': instructor_ids[2],
            'max_students': 40,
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
            'instructor_id': instructor_ids[0],
            'max_students': 35,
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
            'instructor_id': instructor_ids[1],
            'max_students': 50,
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
            'instructor_id': instructor_ids[2],
            'max_students': 20,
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
            'instructor_id': instructor_ids[1],
            'max_students': 0,
            'start_date': '2025-01-10',
            'end_date': '2025-01-17',
        },
    ]
    
    created_count = 0
    for course in courses_data:
        # Check if course already exists
        cursor.execute(
            "SELECT id FROM academy_course WHERE name = %s",
            (course['name'],)
        )
        
        if cursor.fetchone():
            print(f"Course '{course['name']}' already exists, skipping...")
            continue
        
        # Insert course
        cursor.execute("""
            INSERT INTO academy_course (
                name, sequence, short_description, description, duration, level,
                price, instructor_id, max_students, enrolled_count, is_full,
                state, website_published, start_date, end_date,
                active, create_date, write_date, create_uid, write_uid
            ) VALUES (
                %s, %s, %s, %s, %s, %s, %s, %s, %s, 0, FALSE, 'published', TRUE,
                %s, %s, TRUE, NOW(), NOW(), 1, 1
            )
        """, (
            course['name'], course['sequence'], course['short_description'],
            course['description'], course['duration'], course['level'],
            course['price'], course['instructor_id'], course['max_students'],
            course['start_date'], course['end_date']
        ))
        
        created_count += 1
        print(f"Created course: {course['name']}")
    
    return created_count

def create_website_menu(cursor):
    """Create website menu items"""
    
    # Get website ID
    cursor.execute("SELECT id FROM website LIMIT 1")
    website_result = cursor.fetchone()
    website_id = website_result[0] if website_result else 1
    
    # Check if main menu exists
    cursor.execute("""
        SELECT id FROM website_menu 
        WHERE url = '/academy' AND name = 'Academy'
    """)
    
    if cursor.fetchone():
        print("Website menu already exists, skipping...")
        return
    
    # Create main Academy menu
    cursor.execute("""
        INSERT INTO website_menu (name, url, parent_id, sequence, website_id, create_date, write_date)
        VALUES ('Academy', '/academy', 
                (SELECT id FROM website_menu WHERE url = '/' AND parent_id IS NULL LIMIT 1),
                50, %s, NOW(), NOW())
        RETURNING id
    """, (website_id,))
    
    menu_id = cursor.fetchone()[0]
    print("Created 'Academy' menu")
    
    # Create submenu
    cursor.execute("""
        INSERT INTO website_menu (name, url, parent_id, sequence, website_id, create_date, write_date)
        VALUES ('All Courses', '/academy/courses', %s, 10, %s, NOW(), NOW())
    """, (menu_id, website_id))
    
    print("Created 'All Courses' submenu")

def main():
    """Main function to load demo data"""
    try:
        # Connect to database
        print(f"Connecting to database '{DB_CONFIG['database']}'...")
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        print("\n=== Loading Academy Portal Demo Data ===\n")
        
        # Create instructors
        print("Creating instructor partners...")
        instructor_ids = get_or_create_instructors(cursor)
        print(f"Instructors ready: {len(instructor_ids)} instructors\n")
        
        # Create courses
        print("Creating courses...")
        course_count = create_courses(cursor, instructor_ids)
        print(f"\nCreated {course_count} new courses\n")
        
        # Create website menu
        print("Creating website menu...")
        create_website_menu(cursor)
        
        # Commit changes
        conn.commit()
        print("\n=== Demo data loaded successfully! ===")
        print("\nNext steps:")
        print("1. Restart your Odoo server")
        print("2. Visit http://localhost:8069/academy")
        print("3. Check the website menu for 'Academy' link\n")
        
    except psycopg2.Error as e:
        print(f"\nDatabase error: {e}")
        if conn:
            conn.rollback()
    except Exception as e:
        print(f"\nError: {e}")
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
            print("Database connection closed.")

if __name__ == "__main__":
    main()
