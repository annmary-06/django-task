
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Course, Instructor
from .forms import CourseForm, InstructorForm



# COURSE CRUD
def course_list(request):
    courses = Course.objects.all()
    instructors = Instructor.objects.all()
    return render(request, 'course_list.html', {
        'courses': courses,
        'instructors': instructors,
    })


def course_create(request):
    form = CourseForm(request.POST or None)
    if form.is_valid():
        course = form.save()
        messages.success(request, f'Course "{course.title}" created successfully.')
        return redirect('course_list')
    return render(request, 'form_display.html', {'form': form})


def course_update(request, pk):
    course = get_object_or_404(Course, pk=pk)
    form = CourseForm(request.POST or None, instance=course)
    if form.is_valid():
        form.save()
        messages.success(request, f'Course "{course.title}" updated successfully.')
        return redirect('course_list')
    return render(request, 'form_display.html', {'form': form})


def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)
    course.delete()
    messages.success(request, f'Course "{course.title}" deleted successfully.')
    return redirect('course_list')

def instructor_list(request):
    instructors = Instructor.objects.all()
    return render(request, 'instructor_list.html', {'instructors': instructors})


def instructor_create(request):
    form = InstructorForm(request.POST or None)
    if form.is_valid():
        instructor = form.save()
        messages.success(request, f'Instructor "{instructor.name}" created successfully.')
        return redirect('course_list')
    return render(request, 'form_display.html', {'form': form})


def instructor_update(request, pk):
    instructor = get_object_or_404(Instructor, pk=pk)
    form = InstructorForm(request.POST or None, instance=instructor)
    if form.is_valid():
        form.save()
        messages.success(request, f'Instructor "{instructor.name}" updated successfully.')
        return redirect('course_list')
    return render(request, 'form_display.html', {'form': form})


def instructor_delete(request, pk):
    instructor = get_object_or_404(Instructor, pk=pk)
    instructor.delete()
    messages.success(request, f'Instructor "{instructor.name}" deleted successfully.')
    return redirect('course_list')