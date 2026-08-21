import csv

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout

from django.core.paginator import Paginator

from django.db.models import Q

from django.http import HttpResponse

from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from .models import Student
from .forms import StudentForm


# -------------------------
# LOGIN
# -------------------------

def user_login(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('dashboard')

        else:

            messages.error(
                request,
                'Invalid username or password.'
            )

    return render(
        request,
        'students/login.html'
    )


# -------------------------
# LOGOUT
# -------------------------

@login_required
def user_logout(request):

    logout(request)

    return redirect('login')


# -------------------------
# DASHBOARD
# -------------------------

@login_required
def dashboard(request):

    total_students = Student.objects.count()

    male_students = Student.objects.filter(
        gender='Male'
    ).count()

    female_students = Student.objects.filter(
        gender='Female'
    ).count()

    other_students = Student.objects.filter(
        gender='Other'
    ).count()

    first_year = Student.objects.filter(
        year=1
    ).count()

    second_year = Student.objects.filter(
        year=2
    ).count()

    third_year = Student.objects.filter(
        year=3
    ).count()

    recent_students = Student.objects.order_by(
        '-created_at'
    )[:5]

    context = {
        'total_students': total_students,
        'male_students': male_students,
        'female_students': female_students,
        'other_students': other_students,
        'first_year': first_year,
        'second_year': second_year,
        'third_year': third_year,
        'recent_students': recent_students,
    }

    return render(
        request,
        'students/dashboard.html',
        context
    )


# -------------------------
# STUDENT LIST
# -------------------------

@login_required
def student_list(request):

    students = Student.objects.all().order_by(
        '-created_at'
    )

    search = request.GET.get('search', '')
    department = request.GET.get('department', '')
    course = request.GET.get('course', '')
    year = request.GET.get('year', '')

    # Search
    if search:

        students = students.filter(
            Q(name__icontains=search) |
            Q(registration_no__icontains=search) |
            Q(email__icontains=search)
        )

    # Department filter
    if department:

        students = students.filter(
            department__iexact=department
        )

    # Course filter
    if course:

        students = students.filter(
            course__iexact=course
        )

    # Year filter
    if year:

        students = students.filter(
            year=year
        )

    # Pagination
    paginator = Paginator(
        students,
        10
    )

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(
        page_number
    )

    departments = Student.objects.values_list(
        'department',
        flat=True
    ).distinct()

    courses = Student.objects.values_list(
        'course',
        flat=True
    ).distinct()

    context = {
        'page_obj': page_obj,
        'search': search,
        'department': department,
        'course': course,
        'year': year,
        'departments': departments,
        'courses': courses,
    }

    return render(
        request,
        'students/student_list.html',
        context
    )


# -------------------------
# STUDENT DETAIL
# -------------------------

@login_required
def student_detail(request, pk):

    student = get_object_or_404(
        Student,
        pk=pk
    )

    return render(
        request,
        'students/student_detail.html',
        {
            'student': student
        }
    )


# -------------------------
# ADD STUDENT
# -------------------------

@login_required
def student_add(request):

    if request.method == 'POST':

        form = StudentForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Student added successfully.'
            )

            return redirect(
                'student_list'
            )

    else:

        form = StudentForm()

    return render(
        request,
        'students/student_form.html',
        {
            'form': form,
            'title': 'Add Student'
        }
    )


# -------------------------
# EDIT STUDENT
# -------------------------

@login_required
def student_edit(request, pk):

    student = get_object_or_404(
        Student,
        pk=pk
    )

    if request.method == 'POST':

        form = StudentForm(
            request.POST,
            instance=student
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Student updated successfully.'
            )

            return redirect(
                'student_list'
            )

    else:

        form = StudentForm(
            instance=student
        )

    return render(
        request,
        'students/student_form.html',
        {
            'form': form,
            'title': 'Edit Student'
        }
    )


# -------------------------
# DELETE STUDENT
# -------------------------

@login_required
def student_delete(request, pk):

    student = get_object_or_404(
        Student,
        pk=pk
    )

    if request.method == 'POST':

        student.delete()

        messages.success(
            request,
            'Student deleted successfully.'
        )

        return redirect(
            'student_list'
        )

    return render(
        request,
        'students/student_confirm_delete.html',
        {
            'student': student
        }
    )


# -------------------------
# CSV EXPORT
# -------------------------

@login_required
def export_students_csv(request):

    response = HttpResponse(
        content_type='text/csv'
    )

    response[
        'Content-Disposition'
    ] = 'attachment; filename="students.csv"'

    writer = csv.writer(response)

    writer.writerow([
        'Registration No',
        'Name',
        'Email',
        'Phone',
        'Date of Birth',
        'Gender',
        'Course',
        'Department',
        'Year',
        'Address'
    ])

    students = Student.objects.all().order_by(
        'registration_no'
    )

    for student in students:

        writer.writerow([
            student.registration_no,
            student.name,
            student.email,
            student.phone,
            student.dob,
            student.gender,
            student.course,
            student.department,
            student.year,
            student.address
        ])

    return response