===============
Academy Portal
===============

Portal for academy courses and learning materials.

Features
========

* **Course Management**: Create and manage academy courses with detailed information
* **Course Catalog**: Browse all available courses with filtering and search
* **Course Details**: View comprehensive course information including instructor, duration, and pricing
* **Responsive Design**: Mobile-friendly interface using Bootstrap 5
* **Dynamic Content**: QWeb templates with real-time data from Odoo backend
* **Custom Animations**: Smooth UI interactions and card hover effects
* **Instructor Management**: Link courses to instructor partners
* **Enrollment Tracking**: Monitor course capacity and availability

Installation
============

1. Copy the module to your Odoo addons directory
2. Update the apps list: Go to Apps → Update Apps List
3. Search for "Academy Portal"
4. Click Install

Configuration
=============

After installation:

1. Go to Settings → Technical → Database Structure → Models
2. Search for "academy.course" to verify the model is created
3. Access the courses through the website at ``/academy``

Usage
=====

Creating Courses
----------------

1. Navigate to the backend
2. Create course records with the following information:
   
   * Course name and description
   * Duration and difficulty level
   * Pricing information
   * Instructor assignment
   * Start and end dates
   * Maximum student capacity

3. Set the course state to "Published" and enable "Visible on Website"

Frontend Access
---------------

* Homepage: ``/academy``
* Course List: ``/academy/courses``
* Course Detail: ``/academy/course/<id>``

Security
========

The module includes four access levels:

* **Public**: Read-only access to published courses
* **Portal**: Same as public users
* **Internal Users**: Read access to all courses
* **System Administrators**: Full CRUD access

Dependencies
============

* base
* website
* portal

Technical Details
=================

Models
------

**academy.course**
  Main course model with fields:
  
  * name, description, short_description
  * duration, level, price
  * instructor_id (Many2one to res.partner)
  * image fields (1920, 512, 256, 128)
  * max_students, enrolled_count, is_full
  * state, website_published
  * start_date, end_date

Controllers
-----------

* ``/academy``: Homepage with featured courses
* ``/academy/courses``: Complete course listing
* ``/academy/course/<int:course_id>``: Individual course detail page

Assets
------

* **SCSS**: Custom theming in ``static/src/scss/academy_theme.scss``
* **JavaScript**: Animations and interactions in ``static/src/js/academy_animations.js``

Known Issues / Roadmap
======================

* Student enrollment functionality (planned)
* Course progress tracking (planned)
* Certificate generation (planned)
* Payment integration (planned)

Credits
=======

Author
------

* Your Company

Contributors
------------

* Developer Name

Maintainer
----------

This module is maintained by Your Company.

License
-------

LGPL-3
