import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .product import Product


@csrf_exempt
def create_product(request):
    if request.method == "POST":
        data = json.loads(request.body)

        print("DATA:", data)

        product = Product.objects.create(
            title=data.get("title"),
            brand=data.get("brand"),
            price=data.get("price"),
            avail=data.get("avail"),
            rating=data.get("rating"),
            img=data.get("img"),
        )

        return JsonResponse({
            "message": "Product saved",
            "id": product.id,
            "title": product.title,
            "brand": product.brand,
            "price": product.price,
            "avail": product.avail,
            "rating": product.rating,
            "img": product.img,
        })

    return JsonResponse({
        "error": "POST required"
    }, status=405)


def get_products(request):
    if request.method == "GET":
        products = Product.objects.all()

        data = list(products.values(
            "id",
            "title",
            "brand",
            "price",
            "avail",
            "rating",
            "img"
        ))

        return JsonResponse(data, safe=False)

    return JsonResponse({
        "error": "GET required"
    }, status=405)