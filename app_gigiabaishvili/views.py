from django.http import JsonResponse, Http404
from django.views.decorators.http import require_http_methods
from .models import User

@require_http_methods(["GET"])
def all_users(request):
    data = list(User.objects.values('id', 'first_name', 'last_name', 'email', 'gender', 'ip_address'))
    return JsonResponse({'count': len(data), 'results': data})

@require_http_methods(["GET"])
def user_by_id(request, id: int):
    try:
        u = User.objects.values('id', 'first_name', 'last_name', 'email', 'gender', 'ip_address').get(id=id)
    except User.DoesNotExist:
        raise Http404("User not found")
    return JsonResponse(u)

@require_http_methods(["GET"])
def gmail_users(request):
    data = list(User.objects.filter(email__iendswith='@gmail.com').values('id', 'first_name', 'last_name', 'email', 'gender', 'ip_address'))
    return JsonResponse({'count': len(data), 'results': data})
