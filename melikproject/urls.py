"""
URL configuration for melikproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
# Import SimpleJWT views dynamically to avoid static analysis unresolved-import errors
# and provide a harmless fallback if the package is not installed.
try:
    from importlib import import_module
    _simplejwt_views = import_module('rest_framework_simplejwt.views')
    TokenObtainPairView = getattr(_simplejwt_views, 'TokenObtainPairView')
    TokenRefreshView = getattr(_simplejwt_views, 'TokenRefreshView')
except Exception:
    # Fallback minimal views so the app can still be inspected or run
    # without crashing where SimpleJWT is not available; these return 501.
    from django.http import HttpResponse
    from django.views import View

    class TokenObtainPairView(View):
        def post(self, request, *args, **kwargs):
            return HttpResponse('rest_framework_simplejwt not installed', status=501)

    class TokenRefreshView(View):
        def post(self, request, *args, **kwargs):
            return HttpResponse('rest_framework_simplejwt not installed', status=501)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/users/', include('users.urls')),
    path('api/', include('products.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
