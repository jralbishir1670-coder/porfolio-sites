from django.contrib import admin
from .models import Project, Skill, Inquiry, Rating

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'average_rating')
    filter_horizontal = ('tech_stack',)

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category')
    list_filter = ('category',)

@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')

@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('project', 'score', 'ip_address', 'created_at')
    list_filter = ('score', 'project')
