from django.db import models
from django.contrib.auth.models import User # User رو import کن

class Student(models.Model):
    # user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile') # اضافه کردن فیلد user
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile', null=True, blank=True) # اگر نمیخوای اجباری باشه null=True, blank=True رو بذار

    name = models.CharField(max_length=100) # این فیلد هم می‌تونه بمونه یا حذف بشه
    grade = models.CharField(max_length=20)

    def __str__(self):
        # بهتره نام کاربر رو نمایش بدی
        return self.user.username if self.user else self.name # اگر user بود username رو بده، در غیر این صورت name رو


class Assignment(models.Model):
    # با این فیلد می‌تونی هم "تکلیف" داشته باشی هم "نمونه سوال"
    TYPE_CHOICES = (
        ('homework', 'تکلیف'),
        ('assignment', 'نمونه سوال'),
    )

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)  # اختیاریش کردم که گیر نده
    file = models.FileField(upload_to='assignments/', blank=True, null=True)  # فایل هم اختیاری
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='homework')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_type_display()} - {self.title}"


class Submission(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='submissions')
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='submissions')

    file = models.FileField(upload_to='submissions/')
    submitted_at = models.DateTimeField(auto_now_add=True)

    grade = models.IntegerField(null=True, blank=True)
    teacher_comment = models.TextField(blank=True, null=True)
    is_checked = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.student} -> {self.assignment}"