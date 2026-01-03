from django.shortcuts import render
from students.models import Student
from .serializers import StudentSerializers
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
# Create your views here.

@api_view(["GET", "POST"])
def studentsView(request):
    if request.method == "GET":
        students = Student.objects.all()
        serializers = StudentSerializers(students, many =True)
        return Response(serializers.data, status=status.HTTP_200_OK)
    if request.method == "POST":
        serializers= StudentSerializers(data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data, status=status.HTTP_200_OK)
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
 
@api_view(["GET","PUT", "DELETE"])   
def studentsAll(request,pk):
    try:
        students= Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
        serializers=StudentSerializers(students)
        return Response(serializers.data, status=status.HTTP_201_CREATED)
    
    elif request.method == "PUT":
        serializers = StudentSerializers(students, data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data, status=status.HTTP_200_OK)
        else:
            return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "DELETE":
        students.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


