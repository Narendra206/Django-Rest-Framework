from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


def students(request):
    students=[
        {"stu_id":1,"name":"sai","age":21}
    ]
    return HttpResponse(students)


