from django.db import models
from django.conf import settings
# Create your models here.


class userProfile(models.Model):
    user_id = models.AutoField(primary_key=True)
    user_email = models.EmailField(max_length=100, unique=True)
    user_pass = models.CharField(max_length=100)
    user_first_name = models.CharField(max_length=100)
    user_last_name = models.CharField(max_length=100)
    user_middle_name = models.CharField(max_length=100, blank=True, null=True)

    class Role(models.TextChoices):
        ADMIN = 'Admin', 'Admin'
        STUDENT = 'Student', 'Student'
        SUPERADMIN = 'SuperAdmin', 'SuperAdmin'
        
    user_role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.STUDENT,
    )

class adminProfile(models.Model):
    admin_id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(userProfile, on_delete=models.CASCADE, related_name='admin_profile')
    office_designation = models.CharField(max_length=100, unique=True)
    title = models.CharField(max_length=100)

class superAdminProfile(models.Model):
    superadmin_id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(userProfile, on_delete=models.CASCADE, related_name='superadmin_profile')
    office_designation = models.CharField(max_length=100, unique=True)
    title = models.CharField(max_length=100)

class studentProfile(models.Model):
    student_id = models.CharField(max_length=9, unique=True)
    user_id = models.ForeignKey(userProfile, on_delete=models.CASCADE, related_name='student_profile')
    program = models.CharField(max_length=300)
    user_id = models.ForeignKey(userProfile, on_delete=models.CASCADE, related_name='student_profile')

    class College(models.TextChoices):
        CED = 'CED', 'College of Education',
        CHASS = 'CHASS', 'College of Humanities and Social Sciences',
        CEGS = 'CEGS', 'College of Engineering and Geosciences',
        CCIS = 'CCIS', 'College of Computing and Information Sciences',
        COFES = 'COFES', 'College of Forestry and Environmental Studies',
        CMNS = 'CMNS', 'College of Management and Natural Sciences',
        CAS = 'CAS', 'College of Agriculture'
    
    college = models.CharField(
        max_length=20,
        choices=College.choices,
        isnull=False,
    )


