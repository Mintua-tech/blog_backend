from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AnalyticsViewSet

router = DefaultRouter()
# Note: Since the views are implemented as @action methods on a ViewSet, 
# we register the base path and the actions will create the final URLs.
# e.g., /analytics/blog-views/, /analytics/top/, /analytics/performance/
router.register(r'analytics', AnalyticsViewSet, basename='analytics')

urlpatterns = [
    path('', include(router.urls)),
]