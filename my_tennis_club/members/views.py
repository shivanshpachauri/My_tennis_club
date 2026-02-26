from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from .models import Member

def loadingtemplates(url_string_address,context={},request=None):
    template=loader.get_template(url_string_address)
    if context:
        return HttpResponse(template.render(context,request))
    return HttpResponse(template.render())

# Create your views here.
def members(request):
    mymembers=Member.objects.all().values()
    context={
        'mymembers':mymembers,
    }
    return loadingtemplates("all_members.html",context=context,request=request)

def details(request, id):
    mymember2=Member.objects.filter(id=id).values()
    context={
        'mymember':mymember2[0],
    }
    return loadingtemplates("details.html",context=context,request=request)
    
def myfirst(request):
    return loadingtemplates("myfirst.html")

@require_http_methods(["GET", "POST"])
@csrf_exempt
def newmember(request):
    if request.method=="GET":
        return loadingtemplates("newmember.html")   
    firstname = request.POST.get("firstname")
    lastname=request.POST.get("lastname")
    phone=request.POST.get("phone")
    joindate=request.POST.get("joindate")
    member1=Member(firstname=firstname,lastname=lastname,phone=phone,joined_date=joindate)
    member1.save()
    context={
        'mymember':member1
    }
    return loadingtemplates("posted.html",context=context,request=request)


