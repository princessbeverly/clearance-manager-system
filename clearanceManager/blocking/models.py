from django.db import models
from django.conf import setting
from users.models import userProfile
from users.models import adminProfile
# Create your models here.

class clearanceProfile(models.Model):
    clearance_id = models.AutoField(primary_key=True)
    reason_for_blocking = models.CharField(max_length=300)
    block_status = models.BooleanField(default=False)
    blocked_at = models.DateTimeField(auto_now_add=True)
    unblocked_at = models.DateTimeField(auto_now=True)
    unblocked_by = models.ForeignKey('users.adminProfile', on_delete=models.SET_NULL, related_name='unblocked_by', null=True, blank=True)
    '''
    unblocked_by is a foreign key to the adminProfile model, which represents the admin who unblocked the clearance. It is set to null and blank by default, as it may not be applicable in all cases.
    '''
    