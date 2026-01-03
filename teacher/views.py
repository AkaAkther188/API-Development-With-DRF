#from django.shortcuts import render
from .serializers import TeacherSerializers
from teacher.models import Teacher
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
# Create your views here.

@api_view(["GET", "POST"])
def teacherView(request):
    if request.method == "GET":
        teachers= Teacher.objects.all()
        serializers= TeacherSerializers(teachers, many=True)
        return Response(serializers.data, status=status.HTTP_200_OK)
    if request.method == "POST":
        serializers = TeacherSerializers(data=request.data)
        if serializers.is_valid():
           serializers.save()
           return Response(serializers.data, status=status.HTTP_201_CREATED)
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(["GET", "PUT", "DELETE"])
def teacherAll(request,pk):
    try:
        teacher= Teacher.objects.get(pk=pk)
    except Teacher.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == "GET":
        serializers= TeacherSerializers(teacher)
        return Response(serializers.data, status=status.HTTP_201_CREATED)
    
    elif request.method == "PUT":
        serializers= TeacherSerializers(teacher, data=request.data)
        if serializers.is_valid():
           serializers.save()
           return Response(serializers.errors, status=status.HTTP_200_OK)
        else:
           return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "DELETE":
        teacher.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    













