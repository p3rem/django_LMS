from rest_framework import serializers 
from .models import student, aboutus, collegecontact, contactus


class ReactSerializer(serializers.ModelSerializer):
    class Meta:
        model = student
        fields = '__all__'


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = student
        fields = "__all__"


class AboutUsSerializer(serializers.ModelSerializer):
    class Meta:
        model = aboutus
        fields = "__all__"


class CollegeContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = collegecontact
        fields = "__all__"


class ContactUsSerializer(serializers.ModelSerializer):
    class Meta:
        model = contactus
        fields = "__all__"
