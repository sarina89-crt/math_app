from django.shortcuts import render, redirect, get_object_or_404
from django.http import FileResponse, Http404
from django.conf import settings
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Assignment, Submission, Student
import os


# صفحه اصلی
def home(request):
    assignments = Assignment.objects.all()
    return render(request, 'main/home.html', {'assignments': assignments})


def about_us(request):
    return render(request, 'about_us.html')


# دانلود فایل
def download_file(request, filename):
    file_path = os.path.join(settings.MEDIA_ROOT, 'assignments', filename)
    if os.path.exists(file_path):
        return FileResponse(open(file_path, 'rb'), as_attachment=True)
    raise Http404("File not found")


# ورود و خروج
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('teacher_dashboard' if user.is_staff else 'student_dashboard')
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


# پنل دانش‌آموز
# فرض می‌کنیم این مدل‌ها را import کردی:
# from .models import Assignment, Student, Submission
# from django.contrib.auth.decorators import login_required
# from django.shortcuts import render, redirect
# from django.urls import reverse

@login_required
def student_dashboard(request):
    # همه تکالیف را بگیرید
    assignments = Assignment.objects.all().order_by('-created_at')
    
    # دانش‌آموز فعلی را پیدا کنید
    student = Student.objects.filter(user=request.user).first()
    
    student_submissions_for_assignments = {}
    if student:
        # برای هر تکلیف، سابمیشن مربوط به این دانش‌آموز را پیدا کنید
        for assignment in assignments:
            submission = Submission.objects.filter(
                assignment=assignment,
                student=student
            ).first()
            student_submissions_for_assignments[assignment.id] = submission

    return render(request, 'student_dashboard.html', {
        'assignments': assignments,
        'student_submissions': student_submissions_for_assignments,
    })

# توجه: مطمئن شو که تابع upload_homework هم در views.py تعریف شده و درست کار میکنه
# و همچنین مدل‌های Assignment, Student, Submission را import کرده باشی.




# ارسال پاسخ

@login_required
def submit_assignment(request, assignment_id):
    if request.method == 'POST':
        assignment = get_object_or_404(Assignment, id=assignment_id)
        file = request.FILES.get('file')
        
        # سعی کن پروفایل رو بگیری، اگر نبود، بسازش (مخصوصاً اگر دانش‌آموز تازه ثبت‌نام کرده)
        student_profile, created = Student.objects.get_or_create(
            user=request.user,
            defaults={'name': request.user.username, 'grade': 'نامشخص'} 
        )

        if file:
            Submission.objects.update_or_create(
                student=student_profile,
                assignment=assignment,
                defaults={'file': file, 'is_checked': False}
            )
            return redirect('student_dashboard')
            
    return redirect('student_dashboard')

@login_required
def teacher_dashboard(request):
        
        assignments = Assignment.objects.prefetch_related('submissions__student').order_by('-created_at')
        return render(request, 'teacher_dashboard.html', {'assignments': assignments})


# نمره‌دهی
@login_required
def grade_submission(request, submission_id):
    submission = get_object_or_404(Submission, id=submission_id)
    if request.method == 'POST':
        submission.grade = request.POST.get('grade')
        submission.teacher_comment = request.POST.get('teacher_comment')
        submission.is_checked = True
        submission.save()
        return redirect('teacher_dashboard')
    return render(request, 'grade_submission.html', {'submission': submission})

@login_required
def create_assignment(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        # اینجا باید دقیقاً همان اسمی باشد که در create_assignment.html نوشتی
        file = request.FILES.get('assignment_file') 
        
        Assignment.objects.create(
            title=title, 
            description=description, 
            file=file,
            type='homework'
        )
        return redirect('teacher_dashboard')
    return render(request, 'create_assignment.html')
