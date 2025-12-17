from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login

# Create your views here.
def home(request):
    context={
        "photo":"images/arrow.png",
        "arrow":"images/arrow2.png",
        "thank":"images/thankyou2.png"
    }
    return render(request,"home.html",context)

def details(request):
    return render(request,"details.html")

def forms(request):
    return render(request,"form.html")

def tick(request):
    return render(request,"tick.html")

def signin(request):
    if request.method=="POST":
        username=request.POST['username']
        password=request.POST['password']

        if not username:
            return render(request,"signin.html",{
                "error":"Please enter username"
            })
        if not password:
            return render(request,"signin.html",{
                "error":"Please enter password"
            })
        if not password or not username:
            return render(request,"signin.html",{
                "error":"Please enter password and username"
            })
        user=authenticate(
            request,
            username=username,
            password=password
        )
        if not User.objects.filter(username=username).exists():
            return render(request,'signin.html',{
                'error':"you dont have an account"
            })

        if user is None:
            return render(request,'signin.html',{
                'error':"invalid username or password"
            })
        login(request,user)
        return redirect('/')
    
    return render(request,'signin.html')
    

def signup(request):

    if request.method=="POST":
        username=request.POST['username']
        password=request.POST['password']

        if not username:
            return render(request,"signup.html",{
                "error":"Please enter username"
            })
        if not password:
            return render(request,"signup.html",{
                "error":"Please enter password"
            })
        if not password or not username:
            return render(request,"signup.html",{
                "error":"Please enter password and username"
            })
        
        
        if User.objects.filter(username=username).exists():
            return render(request,'signup.html',{
                'error':'User already exists'
            })
        
        User.objects.create_user(
            username=username,
            password=password
        )
        return redirect('signin')
    return render(request,'signup.html')

def account(request):
    return render(request,"accmessage.html")