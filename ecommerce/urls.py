from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

# ✅ Root path view
def home(request):
    return JsonResponse({"message": "Welcome to the E-commerce API"})

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),

    # ✅ Include store app URLs under `/api/`
    path('api/', include('store.urls')),

    # ✅ JWT Token routes
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]

# ✅ Serve media files in development
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


