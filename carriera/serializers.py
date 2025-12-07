from rest_framework.serializers import ModelSerializer
from carriera.models import *
from rest_framework import serializers


class LoginSerializer(ModelSerializer):
    class Meta:
        model = LoginTable
        fields = ['Username', 'Password', 'UserType']  # ensure these match model fields exactly

class UserSerializer(ModelSerializer):
    class Meta:
        model = UserTable
        fields = ['Name', 'DOB', 'Email', 'Qualification', 'Area_Of_Interest', 'PhoneNo']

class CertificateSerializer(ModelSerializer):
    class Meta:
        model=CertificateTable
        fields=['certificate','USER','uploaded_at']

class Resumeserializer(ModelSerializer):
    class Meta:
        model=ResumeTable
        fields=['Resume','USER']       
    
class Jobroleserializer(ModelSerializer):
    class Meta:
        model=JobroleTable
        fields=['id','category','Description','Experience','Job_Role','Salary','HR_id']    


class UserRequestserializer(ModelSerializer):
    class Meta:
        model=UserRequestTable
        fields=['Username','DOB','Email','Qualification','Address','Area_of_Interest','PhoneNo']

class HrRegisterserializer(ModelSerializer):
    class Meta:
        model=HrRegisterTable
        fields=['Name','CompanyId','Email','Address','PhoneNo']
class CollegeSerializer(serializers.ModelSerializer):
    class Meta:
        model = CollegeTable
        fields = ['id', 'collegeName','Address','Email','PhoneNo']         


class Courseserializer(ModelSerializer):
    college = CollegeSerializer() 
    class Meta:
        model=Courses
        fields=['category','college','description','duration','id']

class Complaintserializer(ModelSerializer):
    class Meta:
        model=ComplaintTable
        fields=['Complaint','Reply','USER']

class Collegeserializer(ModelSerializer):
    class Meta:
        model =CollegeTable
        fields=['collegeName','Address','Email','PhoneNo']
                                 
class User_Serializer(ModelSerializer):
    class Meta:
        model=UserTable
        fields=['Name','DOB','Email','Qualification','Area_Of_Interest','PhoneNo']


class Login_Serializer(ModelSerializer):
    class Meta:
        model=LoginTable
        fields=['Username','Password','UserType']
class QuizSerializer(ModelSerializer):
    class Meta:
        model = quizTable
        fields = '__all__'

class ResultSerializer(ModelSerializer):
    class Meta:
        model = ResultTable
        fields = '__all__'        
class HrRegisterSerializer(ModelSerializer):
    class Meta:
        model = HrRegisterTable
        fields = ['id', 'Name', 'Email', 'Address', 'PhoneNo','loginid']   
class applyjobSerializer(ModelSerializer):
    class  Meta:
        model = UserRequestTable

        fields=['USERID','JOBID','Status']   

class CareerSuggestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = CareerSuggestion
        fields = "__all__"
class UserRequestSerializer(serializers.ModelSerializer):
    job_role = serializers.CharField(source='JOBID.Job_Role', read_only=True)
    experience = serializers.CharField(source='JOBID.Experience', read_only=True)
    salary = serializers.CharField(source='JOBID.Salary', read_only=True)
    description = serializers.CharField(source='JOBID.Description', read_only=True)

    class Meta:
        model = UserRequestTable
        fields = ['id', 'Status', 'job_role', 'experience', 'salary', 'description']