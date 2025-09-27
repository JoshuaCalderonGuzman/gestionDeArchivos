from django.urls import path
from .views import UploadView, UploadListView, UploadDeleteView

urlpatterns = [
    path('', UploadView.as_view(), name='upload'),
    path('list/', UploadListView.as_view(), name='list'),
    path('delete/<int:pk>/', UploadDeleteView.as_view(), name='delete'),
]