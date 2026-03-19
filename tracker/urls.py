from django.urls import path, include
from rest_framework import routers
from .views import *

router = routers.DefaultRouter()
router.register(r'status', StatusViewSet)
router.register(r'type', TypeViewSet)
router.register(r'category', CategoryViewSet)
router.register(r'subcategory', SubCategoryViewSet)
router.register(r'ddsrecord', DDSRecordViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('', HomeView.as_view(), name='home'),
    path('ddsrecord/add/', DDSRecordCreateView.as_view(), name='add_ddsrecord'),
    path('ddsrecord/<int:pk>/update/', DDSRecordUpdateView.as_view(), name='update_ddsrecord'),
    path('ddsrecord/<int:pk>/delete/', DDSRecordDeleteView.as_view(), name='delete_ddsrecord'),
]
