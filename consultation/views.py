"""consultation views"""

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from symptoms.models import SymptomReport


@login_required
def consultation_dashboard(request):
    """Provider and user consultation dashboard"""
    from consultation.models import Consultation, Message
    
    # Get active consultations for this user
    consultations = Consultation.objects.filter(
        models.Q(user=request.user) | models.Q(provider__isnull=False)
    ).order_by('-created_at')[:5]
    
    return render(request, 'consultation/dashboard.html', {
        'consultations': consultations,
    })


@login_required
def start_consultation(request):
    """Start a new text-based consultation"""
    from symptoms.models import SymptomReport
    from consultation.models import Consultation
    
    # Get the user's symptom report
    try:
        report = SymptomReport.objects.filter(user=request.user).latest('created_at')
    except SymptomReport.DoesNotExist:
        messages.error(request, 'Please complete the symptom questionnaire first.')
        return redirect('symptoms:index')
    
    # Check if there's already an active consultation
    active = Consultation.objects.filter(user=request.user, status='active').first()
    if active:
        messages.info(request, 'You already have an active consultation.')
        return redirect('consultation:dashboard')
    
    if request.method == 'POST':
        # Create a new consultation
        consultation = Consultation.objects.create(
            user=request.user,
            symptom_report=report,
            status='waiting',
            communication_mode='text',
        )
        messages.success(request, 'Consultation started! Waiting for provider assignment.')
        return redirect('consultation:dashboard')
    
    return render(request, 'consultation/start.html', {
        'report': report,
    })


@login_required
def send_message(request):
    """Send a message in an active consultation"""
    from consultation.models import Consultation, Message
    
    if request.method == 'POST':
        message_text = request.POST.get('message', '').strip()
        if message_text:
            # Get or create active consultation
            consultation, created = Consultation.objects.get_or_create(
                user=request.user,
                defaults={'status': 'active', 'communication_mode': 'text'}
            )
            
            Message.objects.create(
                consultation=consultation,
                sender=request.user,
                text=message_text,
            )
            
            # If this is the first message, mark as connected
            if created:
                consultation.status = 'connected'
                consultation.save()
        
    return redirect('consultation:dashboard')