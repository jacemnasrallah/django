from django.urls import path
from AccountApp.views import AddSpecialtyView, DetailsSpecialty, Home, ListSpecialtyView

urlpatterns = [
    path('home/<str:name>/', Home, name='home'),
    path('specialties/', ListSpecialtyView.as_view(), name='list_specialty'),
    path('details/<int:id>/', DetailsSpecialty, name='details_specialty'),
    path('specialties/create/',AddSpecialtyView.as_view(),name='createSpecialty')
]