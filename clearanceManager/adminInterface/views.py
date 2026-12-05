from django.shortcuts import render
from django.http import HttpResponse
from users.models import userProfile
from users.models import adminProfile
from blocking.models import clearanceProfile
# Create your views here.

def admin_dashboard(request):
    # Get all of the clearance profiles from the database
    clearance_profiles = clearanceProfile.objects.all()

    # Get all of the student profiles from the database
    student_profiles = userProfile.objects.filter(user_role='Student')

    

