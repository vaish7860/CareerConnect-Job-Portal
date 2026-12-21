from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):

    ROLE_CHOICES = (
        ('jobseeker', 'Job Seeker'),
        ('employer', 'Employer'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    phone = models.CharField(max_length=15, blank=True)

    location = models.CharField(max_length=100, blank=True)

    skills = models.TextField(blank=True)

    education = models.CharField(max_length=200, blank=True)

    company_name = models.CharField(max_length=200, blank=True)

    website = models.URLField(blank=True)

    def __str__(self):
        return self.user.username

class Job(models.Model):

    JOB_TYPE_CHOICES = (
        ('full_time', 'Full Time'),
        ('part_time', 'Part Time'),
        ('internship', 'Internship'),
        ('remote', 'Remote'),
    )

    title = models.CharField(max_length=200)

    company_name = models.CharField(max_length=200)

    location = models.CharField(max_length=100)

    job_type = models.CharField(max_length=20, choices=JOB_TYPE_CHOICES)

    salary = models.CharField(max_length=100, blank=True)

    description = models.TextField()

    requirements = models.TextField()

    deadline = models.DateField()

    posted_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='posted_jobs'
    )

    posted_date = models.DateTimeField(auto_now_add=True)

    is_filled = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class Application(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    applicant = models.ForeignKey(User, on_delete=models.CASCADE)
    applied_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Pending')

    def __str__(self):
        return f"{self.applicant.username} - {self.job.title}"