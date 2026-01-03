from django.urls import path
from . import views
urlpatterns = [
    path('teachers/', views.teacherView),
    path('teachers/<int:pk>/', views.teacherAll)
]