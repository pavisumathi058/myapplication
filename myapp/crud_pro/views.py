from django.http import HttpResponse
from django.shortcuts import render,redirect
from . import dpcon

def add(request):
    return render(request,'add.html')# Loads the "Add New Entery"form
def addsave(request):
    name=request.GET["name"]
    regno=request.GET["regno"]
    department=request.GET["department"]
    mail=request.GET["mail"]
    d={
        'name':name,
        'regno':regno,
        'dept':department,
        'mail':mail
    }
    dpcon.col.insert_one(d)#inserts the document into MongoDB
    return redirect('lisdata')#Redirect to list page
def listdata(request):
    dt=list(dpcon.col.find())