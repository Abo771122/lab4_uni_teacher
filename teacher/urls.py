from django.urls import path
from .views import TeacherList, TeacherCreate, TeacherUpdate, TeacherDelete

urlpatterns = [
    path("", TeacherList.as_view(), name="teacher_list"),
    path("create/", TeacherCreate.as_view(), name="teacher_create"),
    path("<int:pk>/edit/", TeacherUpdate.as_view(), name="teacher_edit"),
    path("<int:pk>/delete/", TeacherDelete.as_view(), name="teacher_delete"),
]