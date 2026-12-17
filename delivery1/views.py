
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from delivery1.models import Customer, JobNotification
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required

def index(request):
    return render(request, 'delivery1/index.html')


# Signup page
def open_signup(request):
    return render(request, 'delivery1/signup.html')


# Save signup details
def signup(request):
    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        address = request.POST.get('address')

        customer = Customer(
            username=username,
            password=password,
            email=email,
            mobile=mobile,
            address=address
        )

        customer.save()

        return redirect('open_signin')

    return redirect('open_signup')


# Signin page
def open_signin(request):
    return render(request, 'delivery1/signin.html')


# Login functionality
def signin(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            customer = Customer.objects.get(
                username=username,
                password=password
            )

            jobs = JobNotification.objects.all()

            return render(
                request,
                'delivery1/jobseeker_home.html',
                {
                    'customer': customer,
                    'username': customer.username,
                    'jobs': jobs
                }
            )

        except Customer.DoesNotExist:
            return render(request, 'delivery1/fail.html')

    return redirect('open_signin')

# Logout
def signout(request):
    return redirect('index')


# Admin home
def admin_home(request):
    return render(request, 'delivery1/admin_home.html')


# Open add job page
def open_add_job(request):
    return render(request, 'delivery1/add_job.html')


# Add job
def add_job(request):

    if request.method == 'POST':

        job = JobNotification(
            title=request.POST.get('title'),
            company=request.POST.get('company'),
            location=request.POST.get('location'),
            skills=request.POST.get('skills'),
            experience=request.POST.get('experience'),
            salary=request.POST.get('salary'),
            deadline=request.POST.get('deadline'),
            description=request.POST.get('description')
        )

        job.save()

        return redirect('show_job')

    return redirect('open_add_job')


# Show all jobs
def show_job(request):

    jobs = JobNotification.objects.all()

    return render(
        request,
        'delivery1/show_jobs.html',
        {'jobs': jobs}
    )


# Open update job page
def open_update_job(request, job_id):

    job = get_object_or_404(
        JobNotification,
        id=job_id
    )

    return render(
        request,
        'delivery1/update_job.html',
        {'job': job}
    )


# Update job
def update_job(request, job_id):

    job = get_object_or_404(
        JobNotification,
        id=job_id
    )

    if request.method == 'POST':

        job.title = request.POST.get('title')
        job.company = request.POST.get('company')
        job.location = request.POST.get('location')
        job.skills = request.POST.get('skills')
        job.experience = request.POST.get('experience')
        job.salary = request.POST.get('salary')
        job.deadline = request.POST.get('deadline')
        job.description = request.POST.get('description')

        job.save()

        return redirect('show_job')

    return redirect('open_update_job', job_id=job_id)


# Delete job
def delete_job(request, job_id):

    try:
        job = JobNotification.objects.get(id=job_id)
        job.delete()

        return redirect('show_job')

    except JobNotification.DoesNotExist:
        return HttpResponse('Job not found.')


# Job details
def job_details(request, job_id, username):

    job = get_object_or_404(
        JobNotification,
        id=job_id
    )

    return render(
        request,
        'delivery1/view_details.html',
        {
            'job': job,
            'username': username
        }
    )


# Save job
def save_job(request, job_id, username):

    job = get_object_or_404(
        JobNotification,
        id=job_id
    )

    customer = get_object_or_404(
        Customer,
        username=username
    )

    customer.saved_jobs.add(job)

    return redirect(
        'job_details',
        job_id=job_id,
        username=username
    )
def handle_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        # Authenticate the user
        user = authenticate(request, username=username, password=password)

        if user is not None:

            login(request, user)

            # Check if the user is an admin
            if user.is_staff:
                return redirect('admin_dashboard')

            else:
                return redirect('user_dashboard')

        else:
            return render(request, 'delivery1/fail.html')

    return HttpResponse("Invalid request")
# Admin Dashboard View
@login_required
def admin_dashboard(request):
    return render(request, 'delivery1/admin_dashboard.html')


# User Dashboard View
@login_required
def user_dashboard(request):
    return render(request, 'delivery1/user_dashboard.html')


