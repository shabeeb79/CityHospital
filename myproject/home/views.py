from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import departments,Doctors,Booking
from .forms import BookingForm
from django.contrib.auth import authenticate,login

def index(request):
    numbers={'num1':10,'numbs':["shabeeb","subair","haoi"]}
    return render(request, 'home.html',numbers)
def about(request):
    return render(request, 'about.html')
def contact(request):
    return render(request, 'contact.html')
def doctors(request):
    context={
        "doc":Doctors.objects.all()
    }
    return render(request, 'doctors.html', context)
def Register(request):
    if request.method == 'POST':
        RegForm = RegisterForm(re)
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
# def sum(request):
#     if request.method == "POST":
#         num1 = request.POST['number1']
#         num2 = request.POST['number2']
#         summ = int(num1)+int(num2)
#         return render(request, 'Form.html', {"sum":summ})
#     return render(request, 'Form.html')
  