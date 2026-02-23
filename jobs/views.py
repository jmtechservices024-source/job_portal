from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import JobForm
from .models import Job

def home(request):
    jobs = Job.objects.all().order_by('-created_at')[:10]  # Recent jobs
    return render(request, 'jobs/home.html', {'jobs': jobs})

@login_required
def dashboard(request):
    if request.user.profile.role == 'recruiter':
        jobs = Job.objects.filter(posted_by=request.user.profile)
    else:
        jobs = Job.objects.all()  # Filter by preferences later
    return render(request, 'jobs/dashboard.html', {'jobs': jobs})

@login_required
def post_job(request):
    if request.user.profile.role != 'recruiter':
        return redirect('dashboard')
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.posted_by = request.user.profile
            job.save()
            return redirect('dashboard')
    else:
        form = JobForm()
    return render(request, 'jobs/post_job.html', {'form': form})

def search_jobs(request):
    query = request.GET.get('q')
    if query:
        jobs = Job.objects.filter(title__icontains=query) | Job.objects.filter(category__icontains=query)  # Basic search
    else:
        jobs = Job.objects.all()
    return render(request, 'jobs/search.html', {'jobs': jobs})