"""assessment views"""

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from symptoms.models import SymptomReport
from .assessment import run_assessment, initialize_condition_groups


def assessment_dashboard(request):
    """Assessment dashboard - view previous results"""
    from symptoms.models import SymptomReport
    
    if request.method == 'POST':
        # Re-run assessment if needed
        pass
    
    # Get recent assessment results for this user
    reports = SymptomReport.objects.filter(user=request.user).order_by('-created_at')[:5]
    
    return render(request, 'assessment/dashboard.html', {
        'reports': reports,
    })


@login_required
def run_assessment_view(request):
    """Run assessment on a symptom report"""
    from symptoms.models import SymptomReport
    
    # Get or create the latest symptom report
    report, created = SymptomReport.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        # Update report from form data
        report.symptom_type = request.POST.get('symptom_type', report.symptom_type)
        report.duration = request.POST.get('duration', report.duration)
        report.severity = int(request.POST.get('severity', report.severity))
        report.location = request.POST.get('location', report.location)
        report.additional_info = request.POST.get('additional_info', report.additional_info)
        report.save()
        
        # Run the assessment
        result = run_assessment(report)
        
        messages.success(request, 'Assessment completed successfully!')
        return redirect('symptoms:results')
    
    return render(request, 'assessment/run.html', {
        'report': report,
    })