from django.urls import path
from . import views

urlpatterns = [

    # صفحه اصلی
    path('', views.home, name='home'),

    # درباره ما
    path('about_us/', views.about_us, name='about_us'),

    # ورود
    path('login/', views.login_view, name='login'),

    # خروج
    path('logout/', views.logout_view, name='logout'),

    # پنل دانش‌آموز
    path(
        'student-dashboard/',
        views.student_dashboard,
        name='student_dashboard'
    ),
    #       path(
    #     'upload-homework/<int:assignment_id>/',  # اضافه شدن <int:assignment_id>
    #     views.submit_assignment,
    #     name='upload_homework'  # یا می‌توانید اسم را هم به ;'submit_assignment' تغییر دهید
    # ),



    # پنل معلم
    path(
        'teacher-dashboard/',
        views.teacher_dashboard,
        name='teacher_dashboard'
    ),

    # ارسال تکلیف
        path(
        'upload-homework/<int:assignment_id>/',  # نام مسیر و پارامتر assignment_id را اضافه کردیم
        views.submit_assignment,
        name='upload_homework' # نام مسیر را هم به upload_homework تغییر دادیم
    ),


    # نمره‌دهی
    path(
        'grade-submission/<int:submission_id>/',
        views.grade_submission,
        name='grade_submission'
    ),

    # دانلود فایل
    path(
        'download/<str:filename>/',
        views.download_file,
        name='download_file'
    ),
    path('create-assignment/', views.create_assignment, name='create_assignment'),


]