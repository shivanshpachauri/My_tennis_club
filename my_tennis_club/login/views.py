from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from .models import Signup
# from Signup.models import Signup
# Create your views here.
def loadingtemplates(url_string_address,context={},request=None):
    try:
        template=loader.get_template(url_string_address)
        if context:
            return HttpResponse(template.render(context,request))
        return HttpResponse(template.render())
    except Exception as e:
        return HttpResponse(str(e))

@require_http_methods(["GET","POST"])
@csrf_exempt
def signup(request):
    if request.method=='GET':
        return loadingtemplates("signup.html")
    
    name=request.POST.get("name")
    email=request.POST.get("email")
    password=request.POST.get("password")
    phone=request.POST.get("phone")
    dob=request.POST.get("dateofbirth")
    signup1=Signup(name=name,email=email,password=password,phone=phone,dateofbirth=dob)
    signup1.save()
    context={
        "signupdetails":signup1
    }
    return loadingtemplates("success.html",context=context,request=request)

@require_http_methods(['GET','POST'])
@csrf_exempt    
def login(request):
    
    email=request.POST.get("email")
    password=request.POST.get("password")
    signupvalues=Signup.objects.filter(email=email,password=password)
    if(signupvalues.exists()):
        context={
            "signupdetails":signupvalues
        }
        return loadingtemplates(url_string_address="success.html",context=context)
    else:
        return loadingtemplates(url_string_address="login1.html")