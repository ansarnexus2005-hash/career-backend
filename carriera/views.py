import datetime
import json
import os
from tkinter import Image
from urllib import request
from django.http import HttpResponse, JsonResponse
from django.core.files.storage import default_storage
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View

from carriera.models import *
from carriera.form import *
from carriera.serializers import *
from cs_career_guidence import settings

from reportlab.pdfgen import canvas
from django.http import FileResponse, Http404
import mimetypes
import pdfplumber 

class LoginView(View):
    def get(self,request):
        return render(request, "Administration/login.html")
    def post(self,request):
        username1 = request.POST['Username']
        password1 = request.POST['Password']
        try:
            obj = LoginTable.objects.get(Username=username1, Password=password1)
            request.session['userid'] = obj.id
            # Handle based on user type
            if obj.UserType =='admin':
                return HttpResponse('''<script>alert("welcome back");window.location='/AdminHome'</script>''')
            elif obj.UserType =='HR':
                 return HttpResponse('''<script>alert("welcome back");window.location='/Homepagehr'</script>''')
            else:
                return HttpResponse('''<script>alert("user not found");window.location='/'</script>''')
        except LoginTable.DoesNotExist:
            #Handle care where login details does not exit  
                return HttpResponse('''<script>alert("invalid username or password");window.location='/'</script>''')
        

# /////////////////////////////////////////////////Administration ////////////////////////////////////////////////
#    
class Complaint(View):
    def get(self,request):
        obj = ComplaintTable.objects.all()
        print(obj)
        return render(request, "Administration/complaint.html", {'val': obj}) 
    
class CompReply(View):
    def post(self,request,complaint_id):
        reply = request.POST['Reply']
        obj = ComplaintTable.objects.get(id=complaint_id)
        obj.Reply=reply
        obj.save()
        return HttpResponse('''<script>alert("reply sended successfully");window.location='/Complaint'</script>''')

class addcource(View):
    def get(self,request):
     college=CollegeTable.objects.all()
     return render(request,'Administration/course.html',{'colleges':college})      
    def post(self,request):
        form=collegecourseform(request.POST)
        if form.is_valid():
            f=form.save(commit=False)
            f.save()
            return HttpResponse('''<script>alert('successfully Registered!');window.location='/viewcourse';</script>''')
class viewcourse(View): 
    def get(self,request):
     cou=Courses.objects.all()
     return render(request,'Administration/viewcourse.html',{'cous':cou})         
class editcourse(View):
    def get(self,request,id):
        editc=Courses.objects.get(id=id)
        return render(request,'Administration/editcourse.html',{'data':editc})   
    def post(self, request, id):
        # Handle form submission
        course = get_object_or_404(Courses, id=id)
        duration = request.POST.get("duration")
        course.duration = duration
        course.save()
        return HttpResponse('''<script>alert("Course Updated Successfully!");window.location="/viewcourse";</script>''' )

class deletecourse(View):
    def get(self,request,id):
       dcourse=Courses.objects.get(id=id)
       dcourse.delete()
       return HttpResponse('''<script>alert("Course Updated Successfully!");window.location="/viewcourse";</script>''' )
class addcertificate(View):
    def get(self, request):
        # Fetch only students who have paid
        certificate = AppliedCource.objects.filter(paymentstatus="completed")
        print(certificate)
        return render(request, 'Administration/addcertificate.html', {'data': certificate})
class generate_certificate(View):    
    def get(self, request, login_id, course_id):
        # Fetch user using Login ID
        student = UserTable.objects.get(LOGIN__id=login_id)
        print(student)
        course = courseTable.objects.get(id=course_id)
        print(course)

        # Certificate directory (store inside media/certificates/)
        cert_dir = os.path.join(settings.MEDIA_ROOT, "certificates")
        os.makedirs(cert_dir, exist_ok=True)  # Create folder if not exists

        # File name and full path
        file_name = f"{student.Name}_{course.course_name}.pdf"
        file_path = os.path.join(cert_dir, file_name)

        # Current date
        completion_date = datetime.date.today().strftime("%d-%m-%Y")

        # Generate PDF and save to file
        c = canvas.Canvas(file_path)
        c.setTitle("Course Certificate")

        # Header
        c.setFont("Helvetica-Bold", 22)
        c.drawCentredString(300, 750, "Certificate of Completion")

        c.setFont("Helvetica", 14)
        c.drawCentredString(300, 700, "This is to certify that")

        # Student Name
        c.setFont("Helvetica-Bold", 18)
        c.drawCentredString(300, 660, student.Name)

        # Course Name
        c.setFont("Helvetica", 14)
        c.drawCentredString(300, 620, "has successfully completed the course")

        c.setFont("Helvetica-Bold", 16)
        c.drawCentredString(300, 580, course.course_name)

        # Duration
        c.setFont("Helvetica", 12)
        c.drawCentredString(300, 550, f"Duration: {course.duration}")

        # Completion Date
        c.setFont("Helvetica", 12)
        c.drawCentredString(300, 530, f"Completion Date: {completion_date}")

        # Congratulations
        c.setFont("Helvetica", 12)
        c.drawCentredString(300, 500, "Congratulations!")

        # Signature line
        c.line(100, 460, 250, 460)
        c.drawString(120, 445, "Authorized Signatory")

        c.showPage()
        c.save()

        # --- Save the certificate in the database ---
        cert_relative_path = f"certificates/{file_name}"

        # Get the LoginTable object (from the student's LOGIN)
        # Check if certificate already exists for this login ID
        cert_obj, created = CertificateTable.objects.get_or_create(USER=student)
        cert_obj.certificate.name = cert_relative_path
        cert_obj.save()

        # --- Return PDF to browser ---
        with open(file_path, "rb") as pdf_file:
            response = HttpResponse(pdf_file.read(), content_type="application/pdf")
            response['Content-Disposition'] = f'inline; filename="{file_name}"'
            return response
        
class requests(View):
    def get(self,request):
        requests=AppliedCource.objects.all()
        return render(request,'Administration/courserequest.html',{'req':requests})        
class approve_request(View):
    def get(self, request, id):
        req = AppliedCource.objects.get(id=id)
        req.coursestatus = 'accepted'
        req.save()
        return HttpResponse('''<script>alert("Successfully Accepted!");window.location="/requests";</script>''')

class reject_request(View):
    def get(self, request, id):
        req = AppliedCource.objects.get(id=id)
        req.coursestatus = 'rejected'
        req.save()
        return HttpResponse('''<script>alert("Successfully Rejected!");window.location="/requests";</script>''')
class payment(View):
    def get (self,request):
     payment=AppliedCource.objects.all()
     return render(request,'Admin/paymentdetails.html',{'paymentdata':payment})


 
    
class VerifyHR(View):
    def get(self,request):
        obj = HrRegisterTable.objects.all()
        return render(request, "Administration/verifyHR.html", {'val':obj})
class ApproveCompany(View):
    def get(self, request, login_id):
        obj=LoginTable.objects.get(id=login_id)
        print(obj,'??????????')
        obj.UserType = "HR"
        obj.save()
        return HttpResponse('''<script>alert("Successfully Approved!");window.location="/VerifyHR";</script>''')


class RejectCompany(View):
    def get(self, request, login_id):
        obj=LoginTable.objects.get(id=login_id)
        obj.UserType = "rejected"
        obj.save()
        return HttpResponse('''<script>alert("Successfully Rejected!");window.location="/VerifyHR";</script>''')
        
    
class Reply(View):
    def get(self,request):
        return render(request, "Administration/reply.html")  
     
class ViewUser(View):
    def get(self,request):
        obj = UserTable.objects.all()
        return render(request, "Administration/viewuser.html",{'val':obj})   
class deleteuser(View):
    def get(self,request,id):
        obj=LoginTable.objects.get(id=id)    
        obj.delete()
        return HttpResponse('''<script>alert('Deleted Succesfully');window.location='/ViewUser'</script>''')
    
class AdminHome(View):
    def get(self,request):
        return render(request, "Administration/homepage.html")
    

    
class Logout(View):
    def get(self,request):
        return HttpResponse('''<script>alert('logout successfully');window.location='/'</script>''')
    


    
# /////////////////////////////////////////////////// HR ///////////////////////////////////////////////////
class jobrole(View):
    def get(self, request):
        category=courseTable.objects.all()
        return render(request, 'HR/jobrole.html',{'cate':category})

    def post(self, request):
      
        c = JobroleForm(request.POST)
        d = HrRegisterTable.objects.get(loginid__id=request.session['userid'])
        if c.is_valid():
            reg = c.save(commit=False)
            reg.HR_id = d
            reg.save()
            return HttpResponse('''<script>alert('Added successfully');window.location='/Viewjobrole'</script>''')
        else:
            # Return the same form page with errors displayed
            return render(request, 'HR/jobrole.html', {'form': c, 'errors': c.errors})
class Viewjobrole(View):
    def get(self,request):
        obj=JobroleTable.objects.all()
        return render(request,"HR/viewjobrole.html",{'val':obj})
    
class Editjobrole(View):
    def get(self,request,c_id):
        obj = JobroleTable.objects.get(id=c_id)
        return render(request,'HR/Editjobrole.html',{'val': obj})
    def post(self,request, c_id):
        obj = JobroleTable.objects.get(id=c_id)
        v=JobroleForm(request.POST, instance=obj)
        print("-------------------->",request.POST)
        if v.is_valid():
            v.save()
            return HttpResponse('''<script>alert('Edited successfully');window.location='/Viewjobrole'</script>''')


class Deletejobrole(View):
    def get(self,request, c_id):
        obj = JobroleTable.objects.get(id=c_id)
        obj.delete()
        return redirect('Viewjobrole')
        
            


class Register(View):
    def get(self, request):
        form = HrRegisterForm()
        return render(request, 'HR/register.html', {'form': form})

    def post(self, request):
        form = HrRegisterForm(request.POST)
        if form.is_valid():
            c = form.save(commit=False)
            
            # Create login entry using Username
            l = LoginTable.objects.create(
                Username=request.POST.get('Username'),
                Password=request.POST.get('Password'),
                UserType='pending'
            )
            
            c.loginid = l  # assign login foreign key
            c.save()
            
            return HttpResponse(
                '''<script>alert('Registered successfully');window.location='/'</script>'''
            )
        else:
            print(form.errors)
            return render(request, 'HR/register.html', {'form': form})
class Viewrequested(View):
    def get(self, request):
        # Fetch all user requests with related job and user info
        userdata = UserRequestTable.objects.select_related('USERID', 'JOBID').all()

        # Prepare a list with resumes for each user request
        user_requests_with_resumes = []
        for userreq in userdata:
            resumes = ResumeTable.objects.filter(USER=userreq.USERID)
            user_requests_with_resumes.append({
                'userreq': userreq,
                'resumes': resumes
            })

        return render(request, 'HR/viewrequested.html', {
            'user_requests_with_resumes': user_requests_with_resumes
        })
class Approve(View):
    def get(self,request,id):
        obj=UserRequestTable.objects.get(id=id)
        obj.Status='selected'
        obj.save()
        return HttpResponse('''<script>alert('Selected');window.location='/Viewrequested'</script>''')
class Reject(View):
    def get(self,request,id):
        obj=UserRequestTable.objects.get(id=id)
        obj.Status='Rejected'
        obj.save()
        return HttpResponse('''<script>alert('Rejected');window.location='/Viewrequested'</script>''')

class view_resume(View):    
  def get (self,request, resume_id):
    resume = get_object_or_404(ResumeTable, id=resume_id)
    print(resume) 
    print('**&&&')
    return render(request, "HR/resume.html", {"resume": resume})    

    
class Homepagehr(View):
    def get(self,request):
        return render(request,'HR/homepagehr.html')
    
class Addcollege(View):
    def get(self,request):
        return render(request,'Administration/collegename.html')
    def post(self,request):
        v=CollegeForm(request.POST)
        print("------------------>", request.POST)
        if v.is_valid():
            v.save()
            return HttpResponse('''<script>alert('College added successfully');window.location='/ViewCollege'</script>''')
        
class DeleteCollege(View):
    def get(self,request, c_id):
        obj = CollegeTable.objects.get(id=c_id)
        obj.delete()
        return redirect('ViewCollege')
    
class EditCollege(View):
    def get(self,request, c_id):
        obj = CollegeTable.objects.get(id=c_id)
        return render(request,'Administration/Editcollege.html',{'val': obj})
    def post(self,request, c_id):
        obj = CollegeTable.objects.get(id=c_id)
        v=CollegeForm(request.POST, instance=obj)
        print("------------------>", request.POST)
        if v.is_valid():
            v.save()
            return HttpResponse('''<script>alert('Edited successfully');window.location='/ViewCollege'</script>''')

    
class ViewCollege(View):
    def get(self,request):
        obj = CollegeTable.objects.all()
        return render(request,'Administration/viewcollege.html',{'val': obj})
    
class Addquestion(View):
    def get(self, request):
        cat = courseTable.objects.all()
        return render(request, 'HR/addquestion.html', {'cate': cat})

    def post(self, request):
        v = Questionform(request.POST)
        print("------------------>", request.POST)

        if v.is_valid():
            # Create an instance but don't save to DB yet
            question_obj = v.save(commit=False)

            # Get company ID from session (assuming you store login id as 'userid')
            company_id = request.session.get('userid')  
            print(company_id)
            Hrobj=HrRegisterTable.objects.get(loginid__id=company_id)

            if not Hrobj:
                return HttpResponse("<script>alert('Session expired. Please log in again.');window.location='/login'</script>")

            # Assign the logged-in company to the question
            question_obj.COMPANYID = Hrobj

            # Save to database
            question_obj.save()

            return HttpResponse("<script>alert('Question added successfully');window.location='/Viewquestion'</script>")

        else:
            return HttpResponse("<script>alert('Invalid form data');window.location='/Addquestion'</script>")
class Viewquestion(View):
    def get(self,request):
        obj=quizTable.objects.all()
        return render(request,"HR/viewquestion.html",{'val':obj})
class Deletequestion(View):
    def get(Self,request):
        obj= quizTable.objects.get(id=id)   
        obj.delete() 
       
        return HttpResponse("<script>alert('Deleted');window.location='/Viewquestion'</script>")
    






# //////////////////////////////////////// API ///////////////////////////////

from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status


class uploadcertificateApi(APIView):
    def get(self,request):
        try:
            uplodcertificateApi=CertificateTable.objects.all()

            if not uplodcertificateApi.exists():
                return Response([],status.HTTP_200_OK)
            
            serializer=CertificateSerializer(Complaint,many=True)
            return Response(serializer.data,status=status.HTTP_200_ok)
        
        except Exception as e:
            return Response({"error":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        



        



#################### API INTEGRATION ###################


import random
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class UserRequest(APIView):
    def generate_account_number(self):
        import random
        # Generate a 10-digit account number
        return str(random.randint(1000000000, 9999999999))

    def post(self, request):
        print("#########", request.data)

        user_serial = UserSerializer(data=request.data)
        login_serial = LoginSerializer(data=request.data)

        user_valid = user_serial.is_valid()
        login_valid = login_serial.is_valid()

        if user_valid and login_valid:
            # ---------------- Create Login ----------------
            password = request.data['Password']
            login_profile = LoginTable.objects.create(
                Username=request.data['Username'],
                Password=password,
                UserType='user'
            )

            # ---------------- Create User ----------------
            user_profile = UserTable.objects.create(
                Name=request.data['Name'],
                DOB=request.data['DOB'],
                Email=request.data['Email'],
                Qualification=request.data['Qualification'],
                Area_Of_Interest=request.data['Area_Of_Interest'],
                PhoneNo=request.data['PhoneNo'],
                LOGIN=login_profile
            )

            # ---------------- Create Bank Account ----------------
           

            # ---------------- Prepare Response ----------------
            response_data = {
                "user": {
                    "id": user_profile.id,
                    "Name": user_profile.Name,
                    "DOB": user_profile.DOB,
                    "Email": user_profile.Email,
                    "Qualification": user_profile.Qualification,
                    "Area_Of_Interest": user_profile.Area_Of_Interest,
                    "PhoneNo": user_profile.PhoneNo,
                    "LOGINID": login_profile.id
                },
               
            }

            return Response(response_data, status=status.HTTP_201_CREATED)

    
class LoginPage(APIView):
    def post(self, request):
        print("##############################")
        response_dict = {}

        username = request.data.get("username")
        password = request.data.get("password")
        print("Username received:", username)
        print("Password received:", password)

        # 1️⃣ Check if username and password are provided
        if not username or not password:
            response_dict["message"] = "failed"
            response_dict["error"] = "Username and password required"
            return Response(response_dict, status=status.HTTP_400_BAD_REQUEST)

        # 2️⃣ Check if user exists
        t_user = LoginTable.objects.filter(Username=username).first()
        print("User object:", t_user)

        if not t_user:
            response_dict["message"] = "Invalid user"
            return Response(response_dict, status=status.HTTP_401_UNAUTHORIZED)

        # 3️⃣ Verify password (case-sensitive match)
        if t_user.Password != password:
            response_dict["message"] = "Invalid password"
            return Response(response_dict, status=status.HTTP_401_UNAUTHORIZED)

        # 4️⃣ Check user type (only 'user' or 'safety' are allowed)
        if t_user.UserType and t_user.UserType.strip().upper() == "USER":
         response_dict["message"] = "success"
         response_dict["login_id"] = t_user.id
         response_dict["user_type"] = t_user.UserType.strip().upper()
         print("Sending response:", response_dict)
         return Response(response_dict, status=status.HTTP_200_OK)



        # 5️⃣ Unauthorized type
        response_dict["message"] = "Unauthorized user type"
        return Response(response_dict, status=status.HTTP_401_UNAUTHORIZED)
    
class uploadresumeApi(APIView):
    def post(self, request):
        try:
            print("######### Incoming request:", request.FILES)
            file = request.FILES['resume']
            print("######### File received:", file.name)

            file_path = f"temp/{file.name}"
            os.makedirs("temp", exist_ok=True)
            with open(file_path, 'wb+') as f:
                for chunk in file.chunks():
                    f.write(chunk)

            print("######### File saved:", file_path)

            text = ""

            if file.name.endswith(".pdf"):
                print("######### Reading PDF")
                import pdfplumber
                with pdfplumber.open(file_path) as pdf:
                    for page in pdf.pages:
                        text += page.extract_text() or ""

            elif file.name.endswith((".png", ".jpg", ".jpeg")):
                print("######### Reading image")
                from PIL import Image
                import pytesseract
                text = pytesseract.image_to_string(Image.open(file_path))

            elif file.name.endswith((".docx", ".doc")):
                print("######### Reading DOCX")
                from docx import Document
                doc = Document(file_path)
                for para in doc.paragraphs:
                    text += para.text + " "

            print("######### Extracted text length:", len(text))

            skills_list = ["Python", "HTML", "CSS", "SQL", "Django", "Flask", "Flutter",
                           "MySQL", "SQLite", "REST", "API", "Git", "GitHub", "VS Code",
                           "Postman", "JSON", "Windows", "Linux", "OOP", "Debugging"]

            extracted_skills = [skill for skill in skills_list if skill.lower() in text.lower()]

            print("######### Extracted skills:", extracted_skills)

            return Response({"skills": extracted_skills}, status=status.HTTP_200_OK)

        except Exception as e:
            print("######### ERROR:", str(e))
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
class CompanyListApi(APIView):
    def get(self, request):
        try:
            companies = HrRegisterTable.objects.all()
            serializer = HrRegisterSerializer(companies, many=True)
            return Response(serializer.data, status=200)
        except Exception as e:
            return Response({"error": str(e)}, status=500)        
        
class QuizApi(APIView):
    def get(self, request, company_id):
        try:
            # Fetch only questions related to this company
            quizzes = quizTable.objects.filter(COMPANYID=company_id)
            
            if not quizzes.exists():
                return Response({"message": "No quiz questions found for this company."},
                                status=status.HTTP_404_NOT_FOUND)
            
            serializer = QuizSerializer(quizzes, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
class SubmitQuizApi(APIView):
    def post(self, request):
        user_id = request.data.get('USERID')
        company_id = request.data.get('COMPANYID')
        answers = request.data.get('answers', [])

        # ✅ Validate User & Company
        user_id1 = UserTable.objects.get(LOGIN_id=user_id)
        company_id1=HrRegisterTable.objects.get(id=company_id)

        print("🟢 USERID:", user_id1)
        print("🟢 COMPANYID:", company_id1)
        print("🟢 Answers:", answers)

        correct_count = 0
        total = len(answers)

        # ✅ Calculate correct answers
        for ans in answers:
            question_id = ans.get('question_id')
            print('*****************')
            print(question_id)
            print('*****************')
            selected = ans.get('selected_option')

            try:
                question = quizTable.objects.get(id=question_id)
                if selected and selected.strip().lower() == question.ans.strip().lower():
                    correct_count += 1
            except quizTable.DoesNotExist:
                print("❌ Question not found:", question_id)
                continue

        # ✅ Compute score & pass/fail
        score = (correct_count / total) * 100 if total > 0 else 0
        cutoff_correct = 3
        passed = correct_count >= cutoff_correct

        print(f"✅ Total: {total} | Correct: {correct_count} | Score: {score} | Passed: {passed}")

        # ✅ Insert only ONE summary record
        ResultTable.objects.create(
            QUESTID=question,
            USERID=user_id1,
            COMPANYID=company_id1,
            score=score,
            passed=passed,
            total_questions=total,
            correct_answers=correct_count,
            is_summary=True
        )

        return Response({
    'userid': user_id1.id,
    'companyid': company_id1.id,
    'score': score,
    'passed': passed,
    'cutoff_correct': cutoff_correct,
    'total_questions': total,
    'correct_answers': correct_count
}, status=status.HTTP_200_OK)
        


class vacancies(APIView):
    def get(self, request, id):
        jobs = JobroleTable.objects.filter(HR_id__id=id)  
        print(jobs)
        serializer = Jobroleserializer(jobs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# views.py

class applyjob(View):
    def post(self, request):

            data = json.loads(request.body.decode('utf-8'))
            user_id = data.get("USERID")
            job_id = data.get("JOBID")

            print("This is login id:", user_id)
            print("This is job id:", job_id)

            # ✅ Validate user & job existence
            user = UserTable.objects.get(LOGIN__id=user_id)
            print(user)
            job = JobroleTable.objects.get(id=job_id)
            print(job)

            # ✅ Check if this user already applied
            if UserRequestTable.objects.filter(USERID=user, JOBID=job).exists():
                return JsonResponse({
                    "message": "You have already applied for this job",
                    "USERID": user_id,
                    "JOBID": job_id,
                    "Status": "Applied"
                }, status=200)

            # ✅ Create new application
            serializer = applyjobSerializer(data={
                "USERID": user.id,
                "JOBID": job.id,
                "Status": "Applied"  # You can also use another default like "Applied"
            })

            if serializer.is_valid():
                serializer.save()
                return JsonResponse({
                    "status": "success",
                    "message": "Application submitted successfully",
                    "USERID": user_id,
                    "JOBID": job_id,
                    "Status": serializer.validated_data.get("Status", "Applied")
                }, status=200)

            else:
                return JsonResponse({
                    "status": "error",
                    "errors": serializer.errors,
                    "USERID": user_id,
                    "JOBID": job_id
                }, status=400)

class viewcollegecourse(APIView):
    def get(self,request):
        course = Courses.objects.all()  
        print('***********************')
        print(course)
        serializer = Courseserializer(course, many=True)
        print(serializer)
        return Response(serializer.data, status=status.HTTP_200_OK)
class SaveCareerSuggestion(APIView):
    def post(self, request):
        print("#########", request.data)
        serializer = CareerSuggestionSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Saved successfully"}, status=200)

        return Response(serializer.errors, status=400)    

        

  
class CertificateUpload(APIView):
    def post(self, request):
            user_id = request.data.get('USERID')
            file = request.FILES.get('certificate_file')

            print("Received USERID:", user_id)
            print("Received FILE:", file)

            if not user_id or not file:
                return Response({'error': 'USERID and file are required'}, status=status.HTTP_400_BAD_REQUEST)

            user = UserTable.objects.get(LOGIN__id=user_id)
            print(user)
            cert = CertificateTable.objects.create(USER=user, certificate=file)

            serializer = CertificateSerializer(cert)
            return Response({'message': 'Certificate uploaded successfully', 'data': serializer.data}, status=status.HTTP_201_CREATED)

class resumeupload(APIView):
    def post(self, request):
            user_id = request.data.get('USERID')
            file = request.FILES.get('certificate_file')

            print("Received USERID:", user_id)
            print("Received FILE:", file)

            if not user_id or not file:
                return Response({'error': 'USERID and file are required'}, status=status.HTTP_400_BAD_REQUEST)

            user = UserTable.objects.get(LOGIN__id=user_id)
            print(user)
            res = ResumeTable.objects.create(USER=user, Resume=file)

            serializer = Resumeserializer(res)
            return Response({'message': 'Certificate uploaded successfully', 'data': serializer.data}, status=status.HTTP_201_CREATED)

class ProfileView(APIView):
    def get(self, request, user_id):
        try:
            user = UserTable.objects.get(LOGIN_id=user_id)
            serializer = UserSerializer(user)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except UserTable.DoesNotExist:
            return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)


class CourseCertificates(APIView):
    def get(self, request, id):
         user = UserTable.objects.get(LOGIN__id=id)
         print(user)
         certificates = CertificateTable.objects.filter(USER=user)
         print(certificates)
         serializer = CertificateSerializer(certificates, many=True, context={'request': request})
         return JsonResponse(serializer.data, safe=False)
class ViewAppliedJobs(APIView):
    def get(self, request, id):
        user = UserTable.objects.get(LOGIN__id=id)
        applications = UserRequestTable.objects.filter(USERID=user)
        serializer = UserRequestSerializer(applications, many=True, context={'request': request})
        print(serializer.data)
        return JsonResponse(serializer.data, safe=False)        
      


        