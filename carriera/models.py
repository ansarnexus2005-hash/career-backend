from django.db import models
 
class LoginTable(models.Model):
  Username = models.CharField(max_length=100)
  Password= models.CharField(max_length=100)
  UserType = models.CharField(max_length=50, null=True,blank=True)

class UserTable(models.Model):
   Name = models.CharField(max_length=100, null=True, blank=True)
   DOB = models.CharField(max_length=100, null=True, blank=True)
   Email = models.CharField(max_length=100, null=True, blank=True)
   Qualification = models.CharField(max_length=100, null=True, blank=True)
   Area_Of_Interest = models.CharField(max_length=100, null=True, blank=True)
   PhoneNo = models.CharField(max_length=100, null=True, blank=True)
   LOGIN = models.ForeignKey(LoginTable, on_delete=models.CASCADE, null=True, blank=True)

class CertificateTable(models.Model):
   certificate=models.FileField(max_length=500,null=True,blank=True,upload_to='usercertificate')
   USER = models.ForeignKey(UserTable, on_delete=models.CASCADE)
   uploaded_at=models.DateField(auto_now_add=True,null=True,blank=True)


class ResumeTable(models.Model):
   Resume = models.FileField(upload_to='Resume',null=True, blank=True)
   uploaded_at = models.DateField(null=True, blank=True,auto_now_add=True)
   USER = models.ForeignKey(UserTable, on_delete=models.CASCADE)

class HrRegisterTable(models.Model):
   Name = models.CharField(max_length=100,unique=True)
   Email = models.CharField(max_length=100,unique=True)
   Address = models.CharField(max_length=100, null=True, blank=True)
   PhoneNo = models.BigIntegerField(null=True, blank=True)
   loginid= models.ForeignKey(LoginTable, on_delete=models.CASCADE, null=True, blank=True)

class courseTable(models.Model):
    category=models.CharField(max_length=200,null=True,blank=True)
   

class JobroleTable(models.Model):
   category=models.ForeignKey(courseTable,on_delete=models.CASCADE,null=True,blank=True)
   Description=models.CharField(max_length=1000)
   Experience = models.CharField(max_length=1000)
   Job_Role = models.CharField(max_length=100)       
   Salary = models.CharField(max_length=50)
   HR_id = models.ForeignKey(HrRegisterTable, on_delete=models.CASCADE,null=True,blank=True)

class UserRequestTable(models.Model):
   USERID=models.ForeignKey(UserTable,on_delete=models.CASCADE,null=True,blank=True)
   JOBID=models.ForeignKey(JobroleTable,on_delete=models.CASCADE,null=True,blank=True)
   Status=models.CharField(max_length=100,null=True,blank=True,default='Applied')
   
class ComplaintTable(models.Model):
   Complaint = models.CharField(max_length=1000)
   Reply = models.CharField(max_length=1000,null=True, blank=True)
   Created_at = models.DateField(auto_now_add=True,null=True, blank=True)
   USER =  models.ForeignKey(UserTable, on_delete=models.CASCADE,null=True,blank=True)

class CollegeTable(models.Model):
   collegeName = models.CharField(max_length=100,null=True, blank=True)
   Address = models.CharField(max_length=100,null=True, blank=True)
   Email = models.CharField(max_length=50)
   PhoneNo = models.BigIntegerField(null=True, blank=True)

class quizTable(models.Model):
   COMPANYID=models.ForeignKey(HrRegisterTable,on_delete=models.CASCADE,null=True,blank=True)
   COURSEID=models.ForeignKey(courseTable,on_delete=models.CASCADE,null=True,blank=True)
   question=models.CharField(max_length=100,null=True, blank=True)
   option1=models.CharField(max_length=100,null=True, blank=True)
   option2=models.CharField(max_length=100,null=True, blank=True)
   option3=models.CharField(max_length=100,null=True, blank=True)
   ans=models.CharField(max_length=100,null=True, blank=True)    
   
class CareerSuggestion(models.Model):
    prompt = models.TextField()
    response = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)  
    USERID=models.ForeignKey(UserTable,on_delete=models.CASCADE,null=True,blank=True)

class ResultTable(models.Model):
    QUESTID = models.ForeignKey(quizTable, on_delete=models.CASCADE, null=True, blank=True)
    USERID = models.ForeignKey(UserTable, on_delete=models.CASCADE, null=True, blank=True)
    COMPANYID = models.ForeignKey(HrRegisterTable, on_delete=models.CASCADE, null=True, blank=True)
    is_correct = models.BooleanField(default=False, null=True, blank=True)
    date = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    # summary fields
    score = models.FloatField(null=True, blank=True)
    passed = models.BooleanField(null=True, blank=True)
    total_questions = models.IntegerField(null=True, blank=True)
    correct_answers = models.IntegerField(null=True, blank=True)
    is_summary = models.BooleanField(default=False)  # 👈 helps differentiate

class Courses(models.Model):
    category = models.CharField(null=True, blank=True, max_length=100)
    college = models.ForeignKey(CollegeTable, on_delete=models.CASCADE, null=True, blank=True)
    description = models.CharField(null=True, blank=True, max_length=100)
    duration = models.IntegerField(null=True, blank=True)



   

   





