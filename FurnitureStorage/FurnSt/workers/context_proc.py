from django.contrib.auth.models import User

def all_users_context(request):
	if request.user.is_authenticated and hasattr(request.user, 'userprofile') and request.user.userprofile.role == 'God':
		return {'all_users': User.objects.select_related('userprofile').all().order_by('username')}
	return {'all_users': []}