from django.shortcuts import render

from myapp.forms import studentForm


# Create your views here.
def index (request):
    return render(request,'users/index.html')
def create_student(request):
    form=studentForm()
    return render(request,'admin/students.html',{'form':form})