"""symptoms views"""

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import SymptomForm


def index(request):
    """Symptom input homepage - landing page"""
    # If user is not authenticated, show landing page with options
    if not request.user.is_authenticated:
        return render(request, 'symptoms/landing.html')
    
    if request.method == 'POST':
        form = SymptomForm(request.POST)
        if form.is_valid():
            # Save the symptom report
            symptom_report = form.save(commit=False)
            symptom_report.user = request.user
            symptom_report.save()
            return redirect('symptoms:results')
    else:
        form = SymptomForm()
    
    return render(request, 'symptoms/index.html', {'form': form})


@login_required
def questionnaire(request):
    """Structured symptom questionnaire"""
    # Check if we already have a symptom report for this user
    from .models import SymptomReport
    report, created = SymptomReport.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        # Process the form step by step
        symptom_type = request.POST.get('symptom_type')
        duration = request.POST.get('duration')
        severity = request.POST.get('severity')
        location = request.POST.get('location')
        additional_info = request.POST.get('additional_info', '')
        
        # Store the answers
        report.symptom_type = symptom_type
        report.duration = duration
        report.severity = severity
        report.location = location
        report.additional_info = additional_info
        report.save()
        
        messages.success(request, 'Symptom information recorded successfully!')
        return redirect('symptoms:results')
    
    return render(request, 'symptoms/questionnaire.html', {
        'report': report,
    })


@login_required
def results(request):
    """Preliminary assessment results"""
    from .models import SymptomReport
    from assessment.assessment import run_assessment
    
    report = SymptomReport.objects.filter(user=request.user).latest('created_at')
    
    # Run the assessment
    assessment_result = run_assessment(report)
    
    return render(request, 'symptoms/results.html', {
        'report': report,
        'result': assessment_result,
    })