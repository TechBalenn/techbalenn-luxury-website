from django.shortcuts import render,redirect
from django.http import HttpResponse, JsonResponse,HttpResponseRedirect
from .models import User
import random
import requests
from django.conf import settings
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
# Create your views here.


def send_otp(mobile , otp):
    try:
        url = f"https://2factor.in/API/V1/{settings.MESSAGE_API_KEY}/SMS/{mobile}/{otp}/OTP1"
        requests.get(url) 
        
    except Exception as e:
        return None

def login_attempt(request):
    if request.method == 'POST':
        mobile = request.POST.get('mobile')
        
        user = User.objects.filter(mobile = mobile).first()
        
        if user is None:
            messages.warning(request, "User not found!")
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
        
        otp = str(random.randint(1000 , 9999))
        user.otp = otp
        user.save()
        send_otp(mobile , otp)
        request.session['mobile'] = mobile
        return redirect('login_otp')        
    return render(request,'accounts/login.html')

def login_otp(request):
    mobile = request.session['mobile']
    context = {'mobile':mobile}
    if request.method == 'POST':
        otp = request.POST.get('otp')
        profile = User.objects.filter(mobile=mobile).first()
        
        if otp == profile.otp:
            user = User.objects.get(id = profile.id)
            login(request , user)
            return redirect('/')
        else:
            messages.warning(request, "Wrong otp.")
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
    
    return render(request,'accounts/login_otp.html' , context)


def register(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')

        check_user = User.objects.filter(email = email).first()
        check_profile = User.objects.filter(mobile = mobile).first()
        
        if check_user or check_profile:
            messages.warning(request, "User already exists")
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
            
        otp = str(random.randint(1000 , 9999))  
        send_otp(mobile , otp)
        
        request.session['mobile'] = mobile
        request.session['email'] = email
        request.session['name'] = name
        request.session['otp'] = otp
        return redirect('otp')
    return render(request,'accounts/register.html')
    

def otp(request):
    mobile = request.session['mobile'] #feaching data from sessions
    email = request.session['email']
    name = request.session['name']
    otp = request.session['otp']

    context = {'mobile':mobile}
    if request.method == 'POST':
        opt = request.POST.get('otp')
        profile = User.objects.filter(mobile=mobile).first()
        
        if opt == otp:
            user = User(email = email , first_name = name, mobile=mobile, otp=otp)
            user.save()
            
            return redirect( '/')
        else:
            messages.warning(request, "Wrong otp.")
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
            
        
    return render(request,'accounts/otp.html' , context)


