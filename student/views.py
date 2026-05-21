from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.http import HttpResponseRedirect
from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView, DeleteView

from student.forms import StudentForm
from student.models import Student


# Create your views here.
class RegisterStudentView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'student/registration.html'
    success_url = reverse_lazy('student_list')

    def form_valid(self, form):
        student = form.save(commit=False)

        raw_password = form.cleaned_data.get('password')
        student.password = make_password(raw_password)

        student.save()

        messages.success(self.request, 'Successfully Registered!')
        return super().form_valid(form)
        # return HttpResponseRedirect(self.get_success_url())

    def form_invalid(self, form):
        return super().form_invalid(form)

class StudentListView(ListView):
    model = Student
    template_name = 'student/form_list.html'
    context_object_name = 'student_list'
    ordering = '-created_at'

class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'student/update.html'
    success_url = reverse_lazy('student_list')

    def form_valid(self, form):
        old_password = get_object_or_404(Student, pk=self.object.pk)

        student = form.save(commit=False)

        new_password = form.cleaned_data.get('password')

        if new_password:
            student.password = make_password(new_password)
        else:
            student.password = old_password.password

        student.save()
        messages.success(self.request, 'Successfully Updated')
        return HttpResponseRedirect(self.get_success_url())

class StudentDeleteView(DeleteView):
    model = Student
    success_url = reverse_lazy('student_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Successfully Deleted')
        return super().delete(request, *args, **kwargs)
