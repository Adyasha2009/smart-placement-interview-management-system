from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from datetime import date
from .models import Interview, Student


@login_required
def student_dashboard(request):
    student = Student.objects.get(user=request.user)

    today = date.today()

    upcoming_interviews = Interview.objects.filter(
        student=student,
        interview_date__gte=today
    ).order_by('interview_date')

    past_interviews = Interview.objects.filter(
        student=student,
        interview_date__lt=today
    ).order_by('-interview_date')

    context = {
        'student': student,
        'upcoming_interviews': upcoming_interviews,
        'past_interviews': past_interviews,
        'total_interviews': upcoming_interviews.count() + past_interviews.count(),
        'upcoming_count': upcoming_interviews.count(),
        'past_count': past_interviews.count(),
    }

    return render(request, 'core/student_dashboard.html', context)


def custom_logout(request):
    logout(request)
    return redirect('login')
