"""provider_dashboard views"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from consultation.models import Consultation
from django.contrib.auth.models import User


@login_required
def provider_dashboard(request):
    """Provider dashboard - priority queue of waiting patients"""
    from django.contrib.auth.models import User
    
    # Get waiting consultations sorted by urgency and waiting time
    waiting = Consultation.objects.filter(status='waiting').order_by('created_at')[:20]
    connected = Consultation.objects.filter(status='connected').order_by('-updated_at')[:10]
    
    # Count waiting patients by urgency based on symptom severity
    urgency_counts = {
        'Emergency': 0,
        'See a provider soon': 0,
        'Self-care': 0,
    }
    
    for consult in waiting:
        if consult.symptom_report:
            severity = consult.symptom_report.severity
            if severity >= 3:
                urgency_counts['Emergency'] += 1
            elif severity >= 2:
                urgency_counts['See a provider soon'] += 1
            else:
                urgency_counts['Self-care'] += 1
        else:
            urgency_counts['Self-care'] += 1
    
    return render(request, 'provider_dashboard/dashboard.html', {
        'waiting': waiting,
        'connected': connected,
        'urgency_counts': urgency_counts,
    })


@login_required
def accept_consultation(request, consultation_id):
    """Provider accepts a consultation"""
    consultation = get_object_or_404(Consultation, id=consultation_id, status='waiting')
    
    # Assign the current user as provider (in a real app, this would look up actual provider users)
    # For now, mark the provider as the authenticated user (if they have provider role)
    consultation.provider = request.user
    consultation.status = 'connected'
    consultation.save()
    
    messages.success(request, f'Consultation accepted! Now connected with {consultation.user.username}.')
    return redirect('provider_dashboard:dashboard')


@login_required
def reject_consultation(request, consultation_id):
    """Provider rejects a consultation"""
    consultation = get_object_or_404(Consultation, id=consultation_id, status='waiting')
    consultation.status = 'waiting'  # Keep it waiting for next provider
    consultation.save()
    
    messages.info(request, 'Consultation rejected. It will remain in the queue.')
    return redirect('provider_dashboard:dashboard')