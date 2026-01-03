from teacher.models import Teacher
from rest_framework import serializers


class TeacherSerializers(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = "__all__"




