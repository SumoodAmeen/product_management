from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RegisterView, LoginView, ProductViewSet, OrderViewSet, UserViewSet, deleteCustomersView, increaseProductQuantity, decreaseProductQuantity, deleteSelectedCustomersView, deleteOrderView

router = DefaultRouter()
router.register('users', UserViewSet, basename='user')
router.register('products', ProductViewSet, basename='products')
router.register('orders', OrderViewSet, basename='orders')

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('', include(router.urls)),
    path('delete/', deleteCustomersView.as_view(), name='delete'),
    path('products/<int:pk>/increase/', increaseProductQuantity.as_view(), name='increase'),
    path('products/<int:pk>/decrease/', decreaseProductQuantity.as_view(), name='decrease'),
    path('delete-selected/', deleteSelectedCustomersView.as_view(), name='delete-selected'),
    path('orders/<int:pk>/delete/', deleteOrderView.as_view(), name='delete-order'),

]