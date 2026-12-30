from django.shortcuts import get_object_or_404, render
from .models import StudentProfile


def profile_list(request):
    students = StudentProfile.objects.all()
    return render(request, 'skills/list.html', {'students': students})


def profile_detail(request, id):
    student = get_object_or_404(StudentProfile, id=id)
    return render(request, 'skills/detail.html', {'student': student})
