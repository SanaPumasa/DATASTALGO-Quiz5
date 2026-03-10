from django.urls import path
from .views import register_view, MyTokenObtainPairView

urlpatterns = [
    path('auth/signup/', register_view, name='register'),
    path('auth/signin/', MyTokenObtainPairView.as_view(), name='token-obtain-pair'),
]
