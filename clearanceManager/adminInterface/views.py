from django.http import JsonResponse
from django.views import View
from .models import userProfile
from .models import studentProfile

class generalTabAdminView(View):
	def get(self, request):  
        # is it necessary for self to be here?

		'''
		 # retrieves the following information of the student
            
            retrieves the following data:
            ID Number
            Last Name
            First Name
            Middle Name
            College
            Reason for Block
            Clearance Status
            Blocked By
            
		'''
		user_role_filter = request.GET.get("user_role.STUDENT", Student)

		studentInfo = userProfile.objects.filter(user_role=user_role_filter).values(
			'user_first_name', 
			'user_last_name', 
			'user_middle_name', 
		)

		user_ids = userProfile.objects.filter(user_id__in=userProfile.objects.filter(user_role=user_role_filter).values_list('user_id', flat=True)).values_list('user_id', flat=True)
		studentProfiles = studentProfile.objects.filter(user_id__in=user_ids).values(
			'student_id',
			'program',
			'college',
		)

		clearanceProfiles = clearanceProfile.objects.filter(user_id__in=user_ids).values(
			'reason_for_blocking',
			'unblocked_by',
			'block_status',
		)

       # Kailangan pako mag set up sa blocking of clearance where in maka input ko easily ug information sa database