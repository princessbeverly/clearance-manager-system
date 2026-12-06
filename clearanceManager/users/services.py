from .models import userProfile, studentProfile
from .models import adminProfile, superAdminProfile

class studentRegistration():
    def __init__(self, first_name, last_name, email, password, role, college):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.password = password
        self.role = role
        self.college = college
    
    def register_student(self):
        # Create a new userProfile instance
        user_profile = userProfile(
            user_email=self.email,
            user_pass=self.password,
            user_first_name=self.first_name,
            user_last_name=self.last_name,
            user_role=self.role
        )
        user_profile.save()

        # Create a new studentProfile instance
        student_profile = studentProfile(
            user_id=user_profile,
            college=self.college
        )
        student_profile.save()

class adminRegistration():
    def __init__(self, first_name, last_name, email, password, role, office_designation, title):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.password = password
        self.role = role
        self.office_designation = office_designation
        self.title = title
    
    def register_admin(self):
        # Create a new userProfile instance
        user_profile = userProfile(
            user_email=self.email,
            user_pass=self.password,
            user_first_name=self.first_name,
            user_last_name=self.last_name,
            user_role=self.role
        )
        user_profile.save()

        # Create a new adminProfile instance
        admin_profile = adminProfile(
            user_id=user_profile,
            office_designation=self.office_designation,
            title=self.title
        )
        admin_profile.save()

class superAdminRegistration():
    def __init__(self, first_name, last_name, email, password, role, office_designation, title):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.password = password
        self.role = role
        self.office_designation = office_designation
        self.title = title
    
    def register_superadmin(self):
        # Create a new userProfile instance
        user_profile = userProfile(
            user_email=self.email,
            user_pass=self.password,
            user_first_name=self.first_name,
            user_last_name=self.last_name,
            user_role=self.role
        )
        user_profile.save()

        # Create a new superAdminProfile instance
        superadmin_profile = superAdminProfile(
            user_id=user_profile,
            office_designation=self.office_designation,
            title=self.title
        )
        superadmin_profile.save()