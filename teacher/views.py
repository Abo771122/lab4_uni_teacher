from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Teacher
from .forms import TeacherForm

class TeacherList(ListView):
    model = Teacher
    template_name = "teacher/list.html"
    context_object_name = "teachers"

class TeacherCreate(CreateView):
    model = Teacher
    form_class = TeacherForm
    template_name = "teacher/form.html"
    success_url = reverse_lazy("teacher_list")

class TeacherUpdate(UpdateView):
    model = Teacher
    form_class = TeacherForm
    template_name = "teacher/form.html"
    success_url = reverse_lazy("teacher_list")

class TeacherDelete(DeleteView):
    model = Teacher
    template_name = "teacher/confirm_delete.html"
    success_url = reverse_lazy("teacher_list")