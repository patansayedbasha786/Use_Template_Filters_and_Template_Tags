from django.shortcuts import render
from datetime import date

# Create your views here.
def home(request):
    return render(request,'home.html')
def student_data(request):
    #student details
    students=[
    {
        "name":"sayed",
        "roll":"0001",
        "department":"cse",
        "marks":[10,20,30,40,50],
        "dob": date(2005,5,7)
    },
    {
        "name":"basha",
        "roll":"0002",
        "department":"cse",
        "marks":[20,30,40,60,70],
        "dob": date(2007,5,7)
    }
    ]

    for student in students:
        total=sum(student["marks"]) 
        avg=total/len(student["marks"])

        #calculations 
        if avg >=80:
            grade="A"
        elif avg >=60:
            grade="B"
        elif avg >=35:
            grade="C"
        else :
            grade="FAIL" 
    

    
      
        student["total"]=total
        student["avg"]=avg
        student["grade"]=grade
        

    
    return render(request,"student.html",{"students":students})
    #calculations 
       