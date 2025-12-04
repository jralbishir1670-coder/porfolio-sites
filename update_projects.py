import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_project.settings')
django.setup()

from portfolio.models import Skill, Project

def add_new_projects():
    # Get existing skills
    python = Skill.objects.get(name='Python')
    django_skill = Skill.objects.get(name='Django')
    html = Skill.objects.get(name='HTML')
    css = Skill.objects.get(name='CSS')
    js = Skill.objects.get(name='JavaScript')
    tailwind = Skill.objects.get(name='Tailwind CSS')
    sqlite = Skill.objects.get(name='SQLite')
    
    # Doctor Appointment System
    doctor_app, created = Project.objects.get_or_create(
        title="Doctor Appointment System",
        defaults={
            "description": "A comprehensive healthcare management platform enabling patients to book appointments, view doctor availability, manage medical records, and receive automated reminders. Features include doctor profiles, appointment scheduling, patient history tracking, and prescription management.",
            "live_link": "http://localhost:8000",
            "repo_link": "https://github.com/example/doctor-appointment",
        }
    )
    if created:
        doctor_app.tech_stack.add(python, django_skill, html, tailwind, js, sqlite)
        print(f"✓ Created project: {doctor_app.title}")
    else:
        print(f"⚠ Project already exists: {doctor_app.title}")
    
    # E-Commerce Website (Static)
    ecommerce, created = Project.objects.get_or_create(
        title="E-Commerce Website",
        defaults={
            "description": "A modern, fully responsive e-commerce website built with vanilla HTML, CSS, and JavaScript. Features include product catalog, shopping cart, product filtering, search functionality, responsive design, and smooth animations. Perfect showcase of frontend development skills.",
            "live_link": "http://localhost:8000",
            "repo_link": "https://github.com/example/ecommerce-static",
        }
    )
    if created:
        ecommerce.tech_stack.add(html, css, js)
        print(f"✓ Created project: {ecommerce.title}")
    else:
        print(f"⚠ Project already exists: {ecommerce.title}")
    
    # Update Online Booking System
    try:
        booking = Project.objects.get(title="Online Booking System")
        booking.title = "Static Portfolio Website"
        booking.description = "A beautiful, responsive portfolio website built entirely with HTML, CSS, and JavaScript. Features include smooth scrolling, animated sections, project showcase, contact form, and modern UI design. Demonstrates proficiency in frontend fundamentals."
        booking.save()
        booking.tech_stack.clear()
        booking.tech_stack.add(html, css, js)
        print(f"✓ Updated project: Online Booking System → {booking.title}")
    except Project.DoesNotExist:
        print(f"⚠ Online Booking System not found, skipping update")
    
    print("\n" + "="*50)
    print(f"Total projects in database: {Project.objects.count()}")
    print("="*50)

if __name__ == '__main__':
    print("Adding new projects and updating existing ones...\n")
    add_new_projects()
    print("\n✅ Done! You can now view these projects at http://127.0.0.1:8000")
    print("📝 To edit projects, visit: http://127.0.0.1:8000/admin")
