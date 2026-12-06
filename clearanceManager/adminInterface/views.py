from django.http import JsonResponse
from django.views import View
from .models import userProfile
from .models import clearanceProfile

class generalTabAdminView(View):
	def get(self, request):  
        # is it necessary for self to be here?

		user_role_filter = request.GET.get("user_role", Student)  # Default to 'Student' if not provided
       