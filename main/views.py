from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from .utils import predict_food
import tempfile

class FoodPredictAPIView(APIView):
    parser_classes = [MultiPartParser, FormParser]

    @swagger_auto_schema(
        operation_description="Rasm yuklab, ovqat turi va ishonchlilikni qaytaradi.",
        manual_parameters=[
            openapi.Parameter(
                name="image",
                in_=openapi.IN_FORM,
                type=openapi.TYPE_FILE,
                description="Ovqat rasmi",
                required=True,
            ),
        ],
    )

    def post(self, request, *args, **kwargs):
        image_file = request.FILES.get("image")
        if not image_file:
            return Response({"error": "Rasm yuborilmadi"}, status=400)

        # 📁 vaqtincha faylga yozamiz
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as temp_file:
            for chunk in image_file.chunks():
                temp_file.write(chunk)
            temp_path = temp_file.name  # fayl yo‘li

        try:
            result = predict_food(temp_path)
            return Response(result)
        except Exception as e:
            return Response({"status": "error", "message": str(e)}, status=500)
