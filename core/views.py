
from django.shortcuts import render
from django.http import JsonResponse, HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
from django.contrib.auth.forms import UserCreationForm
from functools import wraps
from .models import StaffProfile

def patient_required(view_func):
    @wraps(view_func)
    @login_required(login_url='patient_login')
    def wrapper(request, *args, **kwargs):
        if StaffProfile.objects.filter(user=request.user).exists():
            return HttpResponseForbidden(
                "Staff accounts cannot access patient pages."
            )
        return view_func(request, *args, **kwargs)

    return wrapper

# Patient Dashboard
@patient_required
def dashboard(request):
    return render(request, 'core/dashboard.html')


@patient_required
def document_vault(request):
    return render(request, 'core/document_vault.html')


@patient_required
def medicines_allergies(request):
    return render(request, 'core/medicines_allergies.html')


@patient_required
def post_visit_tracker(request):
    return render(request, 'core/post_visit_tracker.html')


@patient_required
def symptom_timeline(request):
    return render(request, 'core/symptom_timeline.html')


@patient_required
def visit_preparation(request):
    return render(request, 'core/visit_preparation.html')

# Health Check
def health_check(request):
    return JsonResponse({
        "status": "healthy",
        "application": "CarePath AI"
    })


# Hospital Staff Dashboard
@login_required
def staff_dashboard(request):

    try:
        staff = StaffProfile.objects.get(user=request.user)

    except StaffProfile.DoesNotExist:
        return HttpResponseForbidden(
            "You do not have staff access."
        )

    if staff.role not in ['receptionist', 'doctor', 'admin']:
        return HttpResponseForbidden(
            "You do not have staff access."
        )

    return render(request, 'core/staff_dashboard.html', {
        'staff': staff
    })

# Hospital Staff Login
def staff_login(request):

    error = ""

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            try:
                staff = StaffProfile.objects.get(user=user)

                if staff.role in ['receptionist', 'doctor', 'admin']:
                    login(request, user)
                    return redirect('staff_dashboard')

            except StaffProfile.DoesNotExist:
                pass

        error = "Invalid staff username or password."

    return render(request, 'core/staff_login.html', {
        'error': error
    })

# Patient Registration
def patient_register(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')

    else:
        form = UserCreationForm()

    return render(request, 'core/patient_register.html', {
        'form': form
    })

def patient_login(request):
    error = ""

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            if not StaffProfile.objects.filter(user=user).exists():
                login(request, user)
                return redirect('dashboard')

        error = "Invalid patient username or password."

    return render(request, 'core/patient_login.html', {'error': error})

def patient_logout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('patient_login')

    return redirect('dashboard')