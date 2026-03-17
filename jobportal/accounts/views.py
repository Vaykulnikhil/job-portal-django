from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout



# Create your views here.
def signup_view(request):

    if request.method == "POST":
            
            username=request.POST['username']
            password=request.POST['password']
            user=User.objects.create_user(username=username,password=password)
            user.save()

            return redirect('/accounts/login/')

    return render(request, 'accounts/signup.html')

def login_view(request):
    if request.method=="POST":
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(request,username=username,password=password)

        if user:
            login(request,user)
            return redirect('/')
    return render(request,'accounts/login.html')
    
def logout_view(request):
    logout(request)
    return redirect('/')
                        
            

