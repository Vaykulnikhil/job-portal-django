from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone



class Job(models.Model):
    title=models.CharField(max_length=200)
    company=models.CharField(max_length=200)
    location=models.CharField(max_length=200)
    description=models.TextField()
    salary=models.IntegerField()
    job_type = models.CharField(max_length=50)
    created_by=models.ForeignKey(User,on_delete=models.CASCADE)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title
    

class Application(models.Model):
    job=models.ForeignKey(Job,on_delete=models.CASCADE)
    applicant=models.ForeignKey(User,on_delete=models.CASCADE)
    resume=models.FileField(upload_to='resumes/')
    status = models.CharField(
        max_length=20,
        choices=[
            ('Pending','Pending'),
            ('Accepted','Accepted'),
            ('Rejected','Rejected')
        ],
        default='Pending')
    applied_at=models.DateTimeField(auto_now_add=True)


    def __str_(self):
        return self.applicant.username
    
class Company(models.Model):

    name = models.CharField(max_length=200)
    logo = models.ImageField(upload_to='company_logo/')
    description = models.TextField()
    website = models.URLField()


class SavedJob(models.Model):

    user = models.ForeignKey(User,on_delete=models.CASCADE)
    job = models.ForeignKey(Job,on_delete=models.CASCADE)