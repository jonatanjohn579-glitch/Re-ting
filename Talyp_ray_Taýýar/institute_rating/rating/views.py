from django.shortcuts import render
from django.http import JsonResponse
from .models import Student, Performance, Faculty
import json

def rating_list(request):
    students = Student.objects.all().select_related('faculty')
    
    data = []
    for student in students:
        try:
            perf = student.performance
            total = perf.total_score()
        except Performance.DoesNotExist:
            total = 0.0
        
        data.append({
            'student': student,
            'total_score': total
        })
    
    # Jemi bal boýunça azalmagy tertipde (iň ýokarydan aşak)
    data.sort(key=lambda x: x['total_score'], reverse=True)
    
    return render(request, 'rating/rating_list.html', {'data': data})

def get_student_details(request, student_id):
    try:
        student = Student.objects.get(id=student_id)
        
        try:
            performance = student.performance
            performance_data = {
                'crit1': performance.crit1,
                'crit2': performance.crit2,
                'crit3': performance.crit3,
                'crit4': performance.crit4,
                'crit5': performance.crit5,
                'crit6': performance.crit6,
                'crit7': performance.crit7,
                'crit8': performance.crit8,
                'crit9': performance.crit9,
                'crit10': performance.crit10,
                'crit11': performance.crit11,
                'crit12': performance.crit12,
                'crit13': performance.crit13,
                'crit14': performance.crit14,
                'crit15': performance.crit15,
                'crit16': performance.crit16,
                'crit17': performance.crit17,
                'total_score': performance.total_score()
            }
        except Performance.DoesNotExist:
            performance_data = {
                'crit1': 0, 'crit2': 0, 'crit3': 0, 'crit4': 0, 'crit5': 0,
                'crit6': 0, 'crit7': 0, 'crit8': 0, 'crit9': 0, 'crit10': 0,
                'crit11': 0, 'crit12': 0, 'crit13': 0, 'crit14': 0, 'crit15': 0,
                'crit16': 0, 'crit17': 0,
                'total_score': 0.0
            }
        
        # Surat URL-ni alyň
        photo_url = None
        if student.photo and hasattr(student.photo, 'url'):
            photo_url = student.photo.url
        
        data = {
            'student': {
                'id': student.id,
                'first_name': student.first_name,
                'last_name': student.last_name,
                'faculty': student.faculty.name,
                'course': student.course,
                'group': student.group,
                'photo': photo_url
            },
            'performance': performance_data
        }
        
        return JsonResponse(data)
        
    except Student.DoesNotExist:
        return JsonResponse({'error': 'Talyp tapylmady'}, status=404)