from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import RegistrationForm
from .models import Application, Job, UserProfile
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.utils import timezone


def home(request):
    return render(request, 'jobs/home.html')


def register(request):

    if request.method == 'POST':

        form = RegistrationForm(request.POST)

        if form.is_valid():

            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )

            UserProfile.objects.create(
                user=user,
                role=form.cleaned_data['role'],
                phone=form.cleaned_data['phone']
            )

            messages.success(request, "Registration successful! Please login.")

            return redirect('login')

    else:
        form = RegistrationForm()

    return render(request, 'jobs/register.html', {'form': form})

def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            if user.is_superuser:
                login(request, user)
                return redirect('/admin/')

            try:
                profile = UserProfile.objects.get(user=user)

            except UserProfile.DoesNotExist:
                messages.error(request, "User profile not found.")
                return redirect('login')

            login(request, user)

            if profile.role == 'jobseeker':
                return redirect('jobseeker_dashboard')

            elif profile.role == 'employer':
                return redirect('employer_dashboard')

        else:
            messages.error(request, "Invalid username or password!")

    return render(request, 'jobs/login.html')


@login_required
def jobseeker_dashboard(request):

    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'jobseeker':
        return redirect('employer_dashboard')

    return render(request, 'jobs/jobseeker_dashboard.html')


@login_required
def employer_dashboard(request):
    profile, created = UserProfile.objects.get_or_create(
        user=request.user,
        defaults={'role': 'employer'}
    )

    if profile.role != 'employer':
        return redirect('home')

    jobs = Job.objects.filter(posted_by=request.user).order_by('-posted_date')

    return render(request, 'jobs/employer_dashboard.html', {
        'profile': profile,
        'jobs': jobs
    })

def logout_view(request):

    logout(request)

    return redirect('home')

@login_required
def post_job(request):

    if request.method == 'POST':
        title = request.POST.get('title')
        company_name = request.POST.get('company_name')
        location = request.POST.get('location')
        job_type = request.POST.get('job_type')
        salary = request.POST.get('salary')
        description = request.POST.get('description')
        requirements = request.POST.get('requirements')
        deadline = request.POST.get('deadline')

        Job.objects.create(
            title=title,
            company_name=company_name,
            location=location,
            job_type=job_type,
            salary=salary,
            description=description,
            requirements=requirements,
            deadline=deadline,
            posted_by=request.user
        )

        return redirect('employer_dashboard')

    return render(request, 'jobs/post_job.html')


@login_required
def edit_job(request, job_id):
    job = Job.objects.get(id=job_id, posted_by=request.user)

    if request.method == 'POST':
        job.title = request.POST.get('title')
        job.company_name = request.POST.get('company_name')
        job.location = request.POST.get('location')
        job.job_type = request.POST.get('job_type')
        job.salary = request.POST.get('salary')
        job.description = request.POST.get('description')
        job.requirements = request.POST.get('requirements')
        job.deadline = request.POST.get('deadline')

        job.save()

        return redirect('employer_dashboard')

    return render(request, 'jobs/edit_job.html', {'job': job})


@login_required
def delete_job(request, job_id):
    job = Job.objects.get(id=job_id, posted_by=request.user)

    if request.method == 'POST':
        job.delete()
        return redirect('employer_dashboard')

    return render(request, 'jobs/delete_job.html', {'job': job})

@login_required
def browse_jobs(request):
    query = request.GET.get('q', '')
    location = request.GET.get('location', '')
    job_type = request.GET.get('job_type', '')

    jobs = Job.objects.filter(is_filled=False)

    # Search by job title or company
    if query:
        jobs = jobs.filter(
            title__icontains=query
        ) | jobs.filter(
            company_name__icontains=query
        )

    # Filter by location
    if location:
        jobs = jobs.filter(location__icontains=location)

    # Filter by job type
    if job_type:
        jobs = jobs.filter(job_type=job_type)

    jobs = jobs.order_by('-posted_date')

    return render(request, 'jobs/browse_jobs.html', {
        'jobs': jobs,
        'query': query,
        'location': location,
        'selected_job_type': job_type
    })

@login_required
def job_detail(request, job_id):
    job = Job.objects.get(id=job_id)

    return render(request, 'jobs/job_detail.html', {'job': job})


@login_required
def apply_job(request, job_id):
    print("APPLY JOB VIEW CALLED!")

    job = Job.objects.get(id=job_id)
    profile = UserProfile.objects.get(user=request.user)

    print("USERNAME:", request.user.username)
    print("ROLE:", profile.role)
    print("JOB FILLED:", job.is_filled)
    print("DEADLINE:", job.deadline)
    print("TODAY:", timezone.localdate())

    if profile.role != 'jobseeker':
        print("REASON: User is not a job seeker")
        return redirect('browse_jobs')

    if job.is_filled:
        print("REASON: Job is filled")
        messages.error(request, "This job is no longer available.")
        return redirect('browse_jobs')

    if job.deadline < timezone.localdate():
        print("REASON: Deadline has passed")
        messages.error(request, "The application deadline has passed.")
        return redirect('browse_jobs')

    if request.method == 'POST':

        already_applied = Application.objects.filter(
            job=job,
            applicant=request.user
        ).exists()

        print("ALREADY APPLIED:", already_applied)

        if already_applied:
            print("REASON: Already applied")
            messages.warning(request, "You have already applied for this job.")
            return redirect('browse_jobs')

        Application.objects.create(
            job=job,
            applicant=request.user
        )

        messages.success(request, "Application submitted successfully!")

        return redirect('jobseeker_dashboard')

    return redirect('job_detail', job_id=job.id)
@login_required
def my_applications(request):

    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'jobseeker':
        return redirect('employer_dashboard')

    applications = Application.objects.filter(
        applicant=request.user
    ).select_related('job').order_by('-applied_date')

    return render(request, 'jobs/my_applications.html', {
        'applications': applications
    })

@login_required
def employer_applications(request):
    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'employer':
        return redirect('jobseeker_dashboard')

    applications = Application.objects.filter(
        job__posted_by=request.user
    ).select_related('job', 'applicant').order_by('-applied_date')

    return render(request, 'jobs/employer_applications.html', {
        'applications': applications
    })

@login_required
def update_application_status(request, application_id):
    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'employer':
        return redirect('jobseeker_dashboard')

    if request.method == 'POST':
        application = Application.objects.get(
            id=application_id,
            job__posted_by=request.user
        )

        status = request.POST.get('status')

        if status in ['Accepted', 'Rejected']:
            application.status = status
            application.save()

            messages.success(
                request,
                f"Application {status.lower()} successfully!"
            )

    return redirect('employer_applications')


@login_required
def jobseeker_profile(request):

    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'jobseeker':
        return redirect('employer_dashboard')

    if request.method == 'POST':

        request.user.first_name = request.POST.get('first_name')
        request.user.last_name = request.POST.get('last_name')
        request.user.email = request.POST.get('email')
        request.user.save()

        profile.phone = request.POST.get('phone')
        profile.location = request.POST.get('location')
        profile.skills = request.POST.get('skills')
        profile.education = request.POST.get('education')
        profile.save()

        messages.success(request, "Profile updated successfully!")

        return redirect('jobseeker_profile')

    return render(request, 'jobs/jobseeker_profile.html', {
        'profile': profile
    })