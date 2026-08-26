import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import User

def get_users(request):
    if request.method == "GET":
        users = User.objects.all()

        data = list(users.values(
            "id",
            "first_name",
            "last_name",
            "grade_level",
            "email",
            "skill_level",
            "shirt_size",
            "confirm_email",
            "guardians_number",
            "school_attending"
        ))

        return JsonResponse(data, safe=False)

    return JsonResponse({
        "error": "GET required"
    }, status=405)