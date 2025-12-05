from django.http import HttpResponse
from django.shortcuts import render,redirect
from . import dbcon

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
    dbcon.col.insert_one(d)#inserts the document into MongoDB
    return redirect('listdata')#Redirect to list page
def listdata(request):
    dt=list(dbcon.col.find())
    return render(request,'list.html',{'var':dt})# passes them to template
def edit(request, regno):
    entry = dbcon.col.find_one({"regno": regno}) # Get record by regno
    if request.method == "POST":
        name = request.POST["name"]
        department = request.POST["department"]
        mail = request.POST["mail"]
        dbcon.col.update_one(
            {"regno": regno},
            {"$set": {
                "name": name,
                "dept": department,
                "mail": mail
            }}
        )
        return redirect('listdata')
    return render(request,"edit.html",{"entry": entry}) # Load form with old data
def delete(request, regno):
    entry = dbcon.col.find_one({"regno": regno})
    dbcon.col.delete_one({"regno": regno})
    return redirect('listdata')

