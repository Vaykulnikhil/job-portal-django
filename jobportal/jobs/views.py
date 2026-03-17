from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.models import User
from .models import Job,Application
from django.contrib.auth import login,logout,authenticate
from .forms import JobForm,ApplicationForm
from django.contrib import messages
from django.core.mail import send_mail
from django.contrib.auth.decorators import login_required
from django.db.models import Q



def home(request):
    query = request.GET.get('q')

    if query:
        jobs = Job.objects.filter(
            Q(title__icontains=query) |
            Q(company__icontains=query) |
            Q(location__icontains=query)
        )
    else:
        jobs = Job.objects.all()

    return render(request,'jobs/home.html',{'jobs':jobs})

def job_detail(request, id):
    job = get_object_or_404(Job, id=id)
    return render(request, 'jobs/job_detail.html', {'job': job})

@login_required
def apply_job(request, id):
    job = get_object_or_404(Job, id=id)
    form = ApplicationForm()

    if request.method == "POST":
        form = ApplicationForm(request.POST, request.FILES)

        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.applicant = request.user
            application.save()

            # EMAIL SEND HERE
            send_mail(
                "job Application",
                f"New application received for {job.title}",
                "admin@jobportal.com",
                ["company@email.com"],
                fail_silently=False,

            )

            messages.success(request, "Application submitted successfully!")

            return redirect('dashboard')

    return render(request, 'jobs/apply.html', {'form': form})

def post_job(request):

    form=JobForm()

    if request.method=="POST":
        form=JobForm(request.POST)

        if form.is_valid():
            job=form.save(commit=False)
            job.created_by = request.user
            job.save()

            return redirect('home')

    return render(request, 'jobs/post_job.html', {'form': form})

def dashboard(request):

    applications = Application.objects.filter(applicant=request.user)

    return render(request, "jobs/dashboard.html", {
        "applications": applications
    })

def search_jobs(request):

    keyword = request.GET.get('keyword')

    jobs = Job.objects.filter(title__icontains=keyword)

    return render(request,'jobs/search.html',{'jobs':jobs})


def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # For now just print (later you can save or send email)
        print(name, email, subject, message)

        messages.success(request, "Message sent successfully!")
        return redirect('contact')

    return render(request, 'jobs/contact.html')