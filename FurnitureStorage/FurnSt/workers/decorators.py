from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages

import logging

logger = logging.getLogger(__name__)

def role_required(*allowed_roles):
	def decorator(view_func):
		@wraps(view_func)
		def _wrapped_view(request, *args, **kwargs):
			if not request.user.is_authenticated:
				messages.error(request, "Вы не авторизованы")
				return redirect('reg:login')

			try:

				logger.info(f"Проверка прав для пользователя: {request.user.username}")
				
				if not hasattr(request.user, 'userprofile'):
					
					msg = "У пользователя нет UserProfile"
					logger.error(msg)
					messages.error(request, msg)

					#messages.error(request, "У пользователя нет профиля")
					return redirect('reg:placeholder')
				#user_role = request.user.userprofile.role

				profile = request.user.userprofile
				logger.info(f"Роль: {profile.role}")	
				if profile.role == 'God':
					logger.info("Доступ разрешён: God")
					return view_func(request, *args, **kwargs)
				if profile.role in allowed_roles:
					logger.info("Доступ разрешён по роли")
					return view_func(request, *args, **kwargs)
				else:
					msg = f"Доступ запрещён: роль {profile.get_role_display()}"
					logger.warning(msg)
					messages.error(request, msg)
					return redirect('reg:placeholder')
				
				#if user_role == 'God':
				#	return view_func(request, *args, **kwargs)
				#if user_role in allowed_roles:
				#	return view_func(request, *args, **kwargs)
				#else:
				#	messages.error(request, f"Доступ запрещён: ваша роль — {request.user.userprofile.get_role_display()}")
				#	return redirect('reg:placeholder')
			except Exception as e:

				logger.exception("Исключение в role_required")

				messages.error(request, "Ошибка проверки прав.")
				return redirect('reg:placeholder')
		return _wrapped_view
	return decorator