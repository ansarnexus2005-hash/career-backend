from django.urls import path

from carriera.views import *
from cs_career_guidence import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',LoginView.as_view(),name='LoginPage'),
    # ///////////////////////////////// ADMIN //////////////////////////////////////////

    path('Complaint',Complaint.as_view(),name='Complaint'),
    path('CompReply/<int:complaint_id>',CompReply.as_view(),name='CompReply'),
    path('VerifyHR',VerifyHR.as_view(),name='VerifyHR'),
    path('ApproveCompany/<int:login_id>/', ApproveCompany.as_view(), name='ApproveCompany'),
    path('RejectCompany/<int:login_id>/', RejectCompany.as_view(), name='RejectCompany'),
    path('ViewUser',ViewUser.as_view(),name='ViewUser'),
    path('deleteuser/<int:id>',deleteuser.as_view(),name='deleteuser'),

    path('Reply',Reply.as_view(),name='Reply'),
    path('AdminHome',AdminHome.as_view(),name='AdminHome'),
    path('addcource',addcource.as_view(),name='addcource'),
    path('viewcourse',viewcourse.as_view(),name='viewcourse'),
    path('editcourse/<int:id>/',editcourse.as_view(),name='editcourse'),
    path('deletecourse/<int:id>/',deletecourse.as_view(),name='deletecourse'),
    path('addcertificate',addcertificate.as_view(),name='addcertificate'),
    path('requests',requests.as_view(),name='requests'),
    path('approve_request/<int:id>/',approve_request.as_view(),name='approve_request'),
    path('reject_request/<int:id>/',reject_request.as_view(),name='approve_request'),
    path("generate_certificate/<int:login_id>/<int:course_id>/", generate_certificate.as_view(), name="generate_certificate"),
   
    path('logout',Logout.as_view(),name='logout'),
    # ///////////////////////////////// HR /////////////////////////////////////////////
    path('jobrole',jobrole.as_view(),name='jobrole'),
    path('Register',Register.as_view(),name='Register'),
    path('Viewjobrole',Viewjobrole.as_view(),name='Viewjobrole'),
    path('Viewrequested/',Viewrequested.as_view(), name='Viewrequested'),
    path('Homepagehr',Homepagehr.as_view(),name='Homepagehr'),
    path('Addcollege',Addcollege.as_view(),name='Addcollege'),
    path('DeleteCollege/<int:c_id>',DeleteCollege.as_view(),name='DeleteCollege'),
    path('EditCollege/<int:c_id>',EditCollege.as_view(),name='EditCollege'),
    path('ViewCollege',ViewCollege.as_view(),name='ViewCollege'),
    path('Editjobrole/<int:c_id>',Editjobrole.as_view(),name='Editjobrole'),
    path('Deletejobrole/<int:c_id>',Deletejobrole.as_view(),name='Deletejobrole'),
    path('Approve/<int:id>/', Approve.as_view(), name='Approve'),
    path('Reject/<int:id>/', Reject.as_view(), name='Reject'),
    path("view_resume/<int:resume_id>/", view_resume.as_view(), name="view_resume"),
    path('Addquestion',Addquestion.as_view(),name='Addquestion'),
    path('Viewquestion',Viewquestion.as_view(),name='Viewquestion'),
     path('Deletequestion/<int:c_id>',Deletequestion.as_view(),name='Deletequestion'),










    # ////////////////////////////////////////// API USER /////////////////////////////////////////
    path('user/loginpageapi/', LoginPage.as_view(), name='loginapi'),
    path('uploadresume/api/',uploadresumeApi.as_view(),name='uploadresume'),
    path('UserRequest/api/',UserRequest.as_view(),name='UserRequestapi'),
    path('questions/api/<int:company_id>/', QuizApi.as_view(), name='quiz_api'),
    path('submitquiz/api/', SubmitQuizApi.as_view(), name='submit_quiz_api'),
    path('companylist/api/', CompanyListApi.as_view(), name='companylist_api'),
    path('vacancies/api/<int:id>/',vacancies.as_view(),name='vacancies'),
    path('applyjob/api/', applyjob.as_view(), name='applyjob'),
    path('viewcollegecourse/api/',viewcollegecourse.as_view(),name='viewcollegecourse'),

    path('payment/',payment.as_view(),name='payment'),
    path('certificate/upload/',CertificateUpload.as_view(), name='certificate-upload'),
    path('resume/upload/',resumeupload.as_view(), name='resumeupload'),
    path('profile/api/<int:user_id>/',ProfileView.as_view(), name='profile_api'),
    path('CourseCertificates/api/<int:id>/', CourseCertificates.as_view(), name='CourseCertificates'),
    path('view_applied_jobs/api/<int:id>/', ViewAppliedJobs.as_view(), name='view_applied_jobs'),
    path("save-suggestion/", SaveCareerSuggestion.as_view()),


]


    

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)