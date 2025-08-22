from rest_framework import generics, permissions, viewsets, status
from rest_framework_simplejwt.views import TokenObtainPairView
from .models import User, Product, Orders
from .serializers import userSerializer,  productSerializer
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from .serializers import orderSerializer
from rest_framework.views import APIView
from rest_framework.response import Response


# Create your views here.

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = userSerializer
    permission_classes = [permissions.AllowAny]

    def get_serializer_context(self):
        return {"request": self.request}



class LoginView(TokenObtainPairView):
    permission_classes = [permissions.AllowAny]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = productSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = orderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin':
            return Orders.objects.all()
        return Orders.objects.filter(customer=user)

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()
    serializer_class = userSerializer

    def get_permissions(self):
        return [permissions.IsAdminUser()]


class deleteCustomersView(APIView):
    permission_classes = [IsAdminUser]

    def delete(self, request):
        count, _ = User.objects.filter(role='customer').delete()
        return Response({"message": f"{count} customers deleted successfully."})


class deleteSelectedCustomersView(APIView):
    permission_classes = [IsAdminUser]

    def delete(self, request):
        ids = request.data.get('ids', [])

        if not ids:

            return Response({"error": "No customer IDs provided"}, status=400)
        deleted_count, _ = User.objects.filter(id__in=ids, role='customer').delete()

        return Response({"message": f"{deleted_count} selected customers deleted successfully."})




class increaseProductQuantity(APIView):
    permission_classes = [IsAdminUser]

    def post(self, request, pk):
        try:
            product = Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return Response({"error": "Product not found"}, status=404)

        try:
            increment = int(request.data.get('quantity'))
        except (TypeError, ValueError):
            return Response({"error": "Quantity must be a positive integer"}, status=400)

        if increment <= 0:
            return Response({"error": "Quantity must be greater than zero"}, status=400)

        product.productQuantity += increment
        product.save()
        return Response({"message": f"Quantity increased to {product.productQuantity}"})


class decreaseProductQuantity(APIView):
    permission_classes = [IsAdminUser]

    def post(self, request, pk):
        try:
            product = Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return Response({"error": "Product not found"}, status=404)

        try:
            decrement = int(request.data.get('quantity'))
        except (TypeError, ValueError):
            return Response({"error": "Quantity must be a positive integer"}, status=400)

        if decrement <= 0:
            return Response({"error": "Quantity must be greater than zero"}, status=400)

        if decrement > product.productQuantity:
            return Response({"error": "Cannot decrease more than available quantity"}, status=400)

        product.productQuantity -= decrement
        product.save()
        return Response({"message": f"Quantity decreased to {product.productQuantity}"})


class deleteOrderView(APIView):
    permission_classes = [IsAdminUser]

    def delete(self, request, pk):
        try:
            order = Orders.objects.get(pk=pk)
        except Orders.DoesNotExist:
            return Response({"error": "Order not found"}, status=404)

        order.delete()
        return Response({"message": f"Order {pk} deleted successfully."})


class deleteSelectedOrdersView(APIView):
    def delete(self, request):
        ids = request.data.get("ids", [])
        if not ids:
            return Response({"message": "No order IDs provided."}, status=status.HTTP_400_BAD_REQUEST)

        orders = Orders.objects.filter(id__in=ids)
        count = orders.count()
        orders.delete()

        return Response({"message": f"{count} selected orders deleted successfully."}, status=status.HTTP_200_OK)