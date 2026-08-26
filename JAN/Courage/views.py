import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import User


@csrf_exempt
def create_user(request):
    if request.method == "POST":
        data = json.loads(request.body)

        print("DATA:", data)

        user = User.objects.create(
            first_name=data.get("first_name"),
            last_name=data.get("last_name"),
            grade_level=data.get("grade_level"),
            email=data.get("email"),
            skill_level=data.get("skill_level"),
            shirt_size=data.get("shirt_size"),
            confirm_email=data.get("confirm_email"),
            guardians_number=data.get("guardians_number"),
            school_attending=data.get("school_attending")
        )

        return JsonResponse({
            "message": "User saved",
            "id": user.id,
            "first_name": user.first_name,
            "last_name": user.last_name,
    
        })

    return JsonResponse({
        "error": "POST required"
    }, status=405)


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