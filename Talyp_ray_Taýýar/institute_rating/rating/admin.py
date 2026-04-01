from django.contrib import admin
from .models import Faculty, Student, Performance

@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['last_name', 'first_name', 'faculty', 'course', 'group', 'show_photo']
    list_filter = ['faculty', 'course']
    search_fields = ['last_name', 'first_name']
    
    def show_photo(self, obj):
        if obj.photo:
            return f'<img src="{obj.photo.url}" width="50" height="50" />'
        return "Surat ýok"
    show_photo.allow_tags = True
    show_photo.short_description = "Surat"

@admin.register(Performance)
class PerformanceAdmin(admin.ModelAdmin):
    list_display = ['student', 'total_score']
    search_fields = ['student__last_name', 'student__first_name']
    
    def total_score(self, obj):
        return obj.total_score()
    total_score.short_description = "Jemi Bal"