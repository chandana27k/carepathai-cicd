from django.shortcuts import render


def dashboard(request):
    return render(request, 'core/dashboard.html')


def document_vault(request):
    return render(request, 'core/document_vault.html')


def medicines_allergies(request):
    return render(request, 'core/medicines_allergies.html')


def post_visit_tracker(request):
    return render(request, 'core/post_visit_tracker.html')


def symptom_timeline(request):
    return render(request, 'core/symptom_timeline.html')


def visit_preparation(request):
    return render(request, 'core/visit_preparation.html')