from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from .models import Project, Skill, Inquiry, Rating
from .forms import InquiryForm, RatingForm, ProjectForm, SkillForm
from django.contrib import messages

def home(request):
    projects = Project.objects.all().order_by('-created_at')
    skills = Skill.objects.all()
    
    # Group skills
    frontend_skills = skills.filter(category='FRONTEND')
    backend_skills = skills.filter(category='BACKEND')
    db_skills = skills.filter(category='DATABASE')
    tools_skills = skills.filter(category='TOOLS')
    
    # Calculate dynamic stats
    projects_count = Project.objects.count()
    total_skills = skills.count()
    years_experience = 3  # You can make this dynamic based on a start date if needed

    if request.method == 'POST':
        form = InquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your message has been sent successfully!')
            return redirect('home')
    else:
        form = InquiryForm()

    context = {
        'projects': projects,
        'frontend_skills': frontend_skills,
        'backend_skills': backend_skills,
        'db_skills': db_skills,
        'tools_skills': tools_skills,
        'form': form,
        'projects_count': projects_count,
        'total_skills': total_skills,
        'years_experience': years_experience,
    }
    return render(request, 'portfolio/home.html', context)

def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    return render(request, 'portfolio/project_detail.html', {'project': project})

def rate_project(request, pk):
    if request.method == 'POST':
        project = get_object_or_404(Project, pk=pk)
        score = request.POST.get('score')
        if score:
            Rating.objects.create(project=project, score=score)
            return JsonResponse({'status': 'success', 'average': project.average_rating})
    return JsonResponse({'status': 'error'}, status=400)

def about(request):
    skills = Skill.objects.all()
    projects_count = Project.objects.count()
    
#    """ # Group skills by category
#     frontend_skills = skills.filter(category='FRONTEND')
#     backend_skills = skills.filter(category='BACKEND')
#     db_skills = skills.filter(category='DATABASE')
#     tools_skills = skills.filter(category='TOOLS')
#     """
    # Calculate dynamic stats
    total_skills = skills.count()
    years_experience = 3  # You can make this dynamic based on a start date if needed
    
    context = {
        # 'frontend_skills': frontend_skills,
        # 'backend_skills': backend_skills,
        # 'db_skills': db_skills,
        # 'tools_skills': tools_skills,
        'projects_count': projects_count,
        'total_skills': total_skills,
        'years_experience': years_experience,
    }
    return render(request, 'portfolio/about.html', context)

# Admin Dashboard Views
@login_required
def admin_dashboard(request):
    """Main admin dashboard with statistics"""
    total_projects = Project.objects.count()
    total_skills = Skill.objects.count()
    total_inquiries = Inquiry.objects.count()
    unread_inquiries = Inquiry.objects.filter(created_at__gte='2024-01-01').count()  # Adjust logic as needed
    total_ratings = Rating.objects.count()
    
    recent_projects = Project.objects.all().order_by('-created_at')[:5]
    recent_inquiries = Inquiry.objects.all().order_by('-created_at')[:5]
    
    # Calculate average rating across all projects
    projects_with_ratings = Project.objects.all()
    avg_rating = sum([p.average_rating for p in projects_with_ratings]) / total_projects if total_projects > 0 else 0
    
    context = {
        'total_projects': total_projects,
        'total_skills': total_skills,
        'total_inquiries': total_inquiries,
        'unread_inquiries': unread_inquiries,
        'total_ratings': total_ratings,
        'avg_rating': avg_rating,
        'recent_projects': recent_projects,
        'recent_inquiries': recent_inquiries,
    }
    return render(request, 'portfolio/admin_dashboard.html', context)

@login_required
def admin_projects(request):
    """Manage all projects"""
    projects = Project.objects.all().order_by('-created_at')
    context = {'projects': projects}
    return render(request, 'portfolio/admin_projects.html', context)

@login_required
def admin_skills(request):
    """Manage all skills"""
    skills = Skill.objects.all().order_by('category', 'name')
    context = {'skills': skills}
    return render(request, 'portfolio/admin_skills.html', context)

@login_required
def admin_inquiries(request):
    """View all inquiries"""
    inquiries = Inquiry.objects.all().order_by('-created_at')
    context = {'inquiries': inquiries}
    return render(request, 'portfolio/admin_inquiries.html', context)

# CRUD Operations for Projects
@login_required
def create_project(request):
    """Create a new project"""
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save()
            messages.success(request, f'Project "{project.title}" has been created successfully!')
            return redirect('admin_projects')
    else:
        form = ProjectForm()
    
    context = {'form': form, 'action': 'Create'}
    return render(request, 'portfolio/project_form.html', context)

@login_required
def edit_project(request, pk):
    """Edit an existing project"""
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            project = form.save()
            messages.success(request, f'Project "{project.title}" has been updated successfully!')
            return redirect('admin_projects')
    else:
        form = ProjectForm(instance=project)
    
    context = {'form': form, 'action': 'Edit', 'project': project}
    return render(request, 'portfolio/project_form.html', context)

@login_required
def delete_project(request, pk):
    """Delete a project"""
    project = get_object_or_404(Project, pk=pk)
    project.delete()
    messages.success(request, f'Project "{project.title}" has been deleted.')
    return redirect('admin_projects')

# CRUD Operations for Skills
@login_required
def create_skill(request):
    """Create a new skill"""
    if request.method == 'POST':
        form = SkillForm(request.POST)
        if form.is_valid():
            skill = form.save()
            messages.success(request, f'Skill "{skill.name}" has been created successfully!')
            return redirect('admin_skills')
    else:
        form = SkillForm()
    
    context = {'form': form, 'action': 'Create'}
    return render(request, 'portfolio/skill_form.html', context)

@login_required
def edit_skill(request, pk):
    """Edit an existing skill"""
    skill = get_object_or_404(Skill, pk=pk)
    if request.method == 'POST':
        form = SkillForm(request.POST, instance=skill)
        if form.is_valid():
            skill = form.save()
            messages.success(request, f'Skill "{skill.name}" has been updated successfully!')
            return redirect('admin_skills')
    else:
        form = SkillForm(instance=skill)
    
    context = {'form': form, 'action': 'Edit', 'skill': skill}
    return render(request, 'portfolio/skill_form.html', context)

@login_required
def delete_skill(request, pk):
    """Delete a skill"""
    skill = get_object_or_404(Skill, pk=pk)
    skill.delete()
    messages.success(request, f'Skill "{skill.name}" has been deleted.')
    return redirect('admin_skills')

@login_required
def delete_inquiry(request, pk):
    """Delete an inquiry"""
    inquiry = get_object_or_404(Inquiry, pk=pk)
    inquiry.delete()
    messages.success(request, 'Inquiry has been deleted.')
    return redirect('admin_inquiries')

def admin_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_active:
            login(request, user)
            return redirect("dashboard")
        else:
            return render(request, "portfolio/login.html", {"error": "Invalid credentials"})
    return render(request, "portfolio/login.html")

@login_required
def logout_view(request):
    logout(request)
    return redirect("login")
