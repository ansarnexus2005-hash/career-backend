from django.forms import ModelForm

from carriera.models import *
from carriera.views import *


class CertificateForm(ModelForm):
    class Meta:
        model=CertificateTable
        fields=['certificate','USER']

class ResumeForm(ModelForm):
    class Meta:
        model=ResumeTable
        fields=['Resume','USER']


class JobroleForm(ModelForm):
    class Meta:
        model=JobroleTable
        fields=['category','Description','Experience','Job_Role','Salary']    

class UserRequestForm(ModelForm):
    class Meta:
        model=UserRequestTable
        fields=['USERID','JOBID','Status']

class HrRegisterForm(ModelForm):
    class Meta:
        model=HrRegisterTable
        fields=['Name','Email','Address','PhoneNo']



class ComplaintForm(ModelForm):
    class Meta:
        model=ComplaintTable
        fields=['Complaint','Reply','USER']
        
class CollegeForm(ModelForm):
    class Meta:
        model =CollegeTable
        fields=['collegeName','Address','Email','PhoneNo']
class Questionform(ModelForm):
    class  Meta:
        model=quizTable

        fields=['COURSEID','question','option1','option2','option3','ans']    
class collegecourseform(ModelForm):
 class Meta:
     model= Courses
     fields=['category','college','description','duration']      
                                 


        