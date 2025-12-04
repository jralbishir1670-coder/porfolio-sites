import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_project.settings')
django.setup()

from portfolio.models import Skill, Project

def add_more_projects():
    # Get existing skills
    python = Skill.objects.get(name='Python')
    django_skill = Skill.objects.get(name='Django')
    html = Skill.objects.get(name='HTML')
    css = Skill.objects.get(name='CSS')
    js = Skill.objects.get(name='JavaScript')
    tailwind = Skill.objects.get(name='Tailwind CSS')
    sqlite = Skill.objects.get(name='SQLite')
    
    # Real Estate Management System
    real_estate, created = Project.objects.get_or_create(
        title="Real Estate Management System",
        defaults={
            "description": "A comprehensive real estate platform featuring property listings, advanced search filters, user authentication with role-based access (buyers, sellers, agents, landlords), property management, messaging system, and transaction processing. Built with Django and modern UI.",
            "live_link": "http://localhost:8000",
            "repo_link": "https://github.com/example/real-estate-system",
        }
    )
    if created:
        real_estate.tech_stack.add(python, django_skill, html, tailwind, js, sqlite)
        print(f"✓ Created project: {real_estate.title}")
    else:
        print(f"⚠ Project already exists: {real_estate.title}")
    
    # Online Booking System
    booking, created = Project.objects.get_or_create(
        title="Online Booking System",
        defaults={
            "description": "A versatile online booking platform for appointments, reservations, and scheduling. Features include calendar integration, real-time availability, automated email notifications, payment processing, booking management dashboard, and customer review system.",
            "live_link": "http://localhost:8000",
            "repo_link": "https://github.com/example/booking-system",
        }
    )
    if created:
        booking.tech_stack.add(python, django_skill, html, css, js, sqlite)
        print(f"✓ Created project: {booking.title}")
    else:
        print(f"⚠ Project already exists: {booking.title}")
    
    # Football Management System
    football, created = Project.objects.get_or_create(
        title="Football Management System",
        defaults={
            "description": "Complete football league management system with team registration, player profiles, match scheduling, live score updates, league standings, statistics tracking, fixture management, and tournament organization. Perfect for local leagues and clubs.",
            "live_link": "http://localhost:8000",
            "repo_link": "https://github.com/example/football-management",
        }
    )
    if created:
        football.tech_stack.add(python, django_skill, html, tailwind, js, sqlite)
        print(f"✓ Created project: {football.title}")
    else:
        print(f"⚠ Project already exists: {football.title}")
    
    # School Management System
    school, created = Project.objects.get_or_create(
        title="School Management System",
        defaults={
            "description": "Comprehensive school administration platform managing students, teachers, courses, grades, attendance, timetables, and parent communication. Features include student enrollment, grade management, attendance tracking, report card generation, and administrative dashboard.",
            "live_link": "http://localhost:8000",
            "repo_link": "https://github.com/example/school-management",
        }
    )
    if created:
        school.tech_stack.add(python, django_skill, html, css, js, sqlite)
        print(f"✓ Created project: {school.title}")
    else:
        print(f"⚠ Project already exists: {school.title}")
    
    print("\n" + "="*50)
    print(f"Total projects in database: {Project.objects.count()}")
    print("="*50)

if __name__ == '__main__':
    print("Adding new projects to the portfolio...\n")
    add_more_projects()
    print("\n✅ Done! You can now view these projects at http://127.0.0.1:8000")
    print("📝 To edit projects, visit: http://127.0.0.1:8000/admin")
