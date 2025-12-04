import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_project.settings')
django.setup()

from portfolio.models import Skill, Project

def populate():
    # Skills
    skills_data = [
        ('HTML', 'FRONTEND', 'fab fa-html5'),
        ('CSS', 'FRONTEND', 'fab fa-css3-alt'),
        ('JavaScript', 'FRONTEND', 'fab fa-js'),
        ('Tailwind CSS', 'FRONTEND', 'fas fa-wind'),
        ('Python', 'BACKEND', 'fab fa-python'),
        ('Django', 'BACKEND', 'fas fa-server'), # using server icon as django specific icon might not be in free set or needs specific class
        ('SQLite', 'DATABASE', 'fas fa-database'),
        ('Git', 'TOOLS', 'fab fa-git-alt'),
        ('VS Code', 'TOOLS', 'fas fa-code'),
    ]

    created_skills = {}
    for name, cat, icon in skills_data:
        skill, created = Skill.objects.get_or_create(name=name, defaults={'category': cat, 'icon_class': icon})
        created_skills[name] = skill
        if created:
            print(f"Created skill: {name}")
        else:
            print(f"Skill already exists: {name}")

    # Project
    p, created = Project.objects.get_or_create(
        title="Portfolio Website",
        defaults={
            "description": "A responsive portfolio website built with Django and Tailwind CSS to showcase my web development projects.",
            "live_link": "http://localhost:8000",
            "repo_link": "https://github.com/example/portfolio",
        }
    )
    if created:
        print(f"Created project: {p.title}")
        p.tech_stack.add(created_skills['Python'], created_skills['Django'], created_skills['Tailwind CSS'], created_skills['HTML'])
        p.save()
    else:
        print(f"Project already exists: {p.title}")

if __name__ == '__main__':
    populate()
