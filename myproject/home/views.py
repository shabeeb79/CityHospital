from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import departments,Doctors,Booking
from .forms import BookingForm
from django.contrib.auth import authenticate,login
from django.contrib.auth.decorators import login_required

def about(request):
    return render(request, 'about.html')
def contact(request):
    return render(request, 'contact.html')
def doctors(request):
    context={
        "doc":Doctors.objects.all()
    }
    return render(request, 'doctors.html', context)
# def Register(request):
#     if request.method == 'POST':
#         RegForm = RegisterForm(re)
def booking(request):
    if request.method=='POST':
        form=BookingForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('conform')
    formm = BookingForm()
    form={
        "formmm":formm
        }
    return render(request, 'booking.html', form)
def department(request):
    context={
        "dep":departments.objects.all()
    }
    return render(request, 'department.html', context)
def conform(request):
    return render(request, 'conformation.html')
def Login(request):
    if request.method =="POST":
        usernamee=request.POST['username']
        Email=request.POST['email']
        passwordd=request.POST['password']
        user = authenticate(request , username=usernamee,Email=Email,password=passwordd)
        if user:
            login(request,user)
            return redirect('home')
        else:
            return HttpResponse("invalid user")
    return render(request, 'Login.html')
@login_required
def index(request):
    return render(request, 'home.html')
