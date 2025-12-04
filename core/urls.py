from django.contrib import admin
from django.urls import path, include
from exams.views import (
    ExamListCreateAPIView,
    ExamRetrieveUpdateDestroyAPIView,
    CourseViewSet,
)
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView
)


router = DefaultRouter()
router.register('courses', CourseViewSet, basename='course')

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
    
    path('api/', include(router.urls)),  # all router endpoints under /api/
    path('api/exams/', ExamListCreateAPIView.as_view(), name='exam-list-create'),
    path('api/exams/<int:pk>/', ExamRetrieveUpdateDestroyAPIView.as_view(), name='exam-rud'),
    path('api/tokens/', obtain_auth_token, name='api-token'),
]
