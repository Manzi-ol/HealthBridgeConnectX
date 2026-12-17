"""assessment rule-based engine

This module implements a rule-based engine that matches user-provided symptoms
to possible SRH condition groups. In Year 1, it covers a small set of condition
groups that people often hesitate to ask about in person due to stigma.
"""

from .models import ConditionGroup, ConditionSymptomMatch, AssessmentResult


# Year 1 condition groups - SRH related conditions people hesitate to ask about
CONDITION_GROUPS = {
    'yeast_infection': {
        'name': 'Yeast Infection',
        'description': 'Common fungal infection causing itching, discharge, and irritation',
        'urgency': 'selfcare',
        'symptoms': {
            'abdominal': ['itching', 'burning', 'white discharge'],
            'vaginal': ['itching', 'thick white discharge', ' irritation'],
        },
        'keyword_priority': ['vaginal', 'abdominal'],
    },
    'bacterial_vaginosis': {
        'name': 'Bacterial Vaginosis',
        'description': 'Bacterial imbalance causing abnormal discharge and odor',
        'urgency': 'soon',
        'symptoms': {
            'vaginal': ['fishy odor', 'gray discharge', 'mild itching'],
            'abdominal': ['mild discomfort'],
        },
        'keyword_priority': ['vaginal', 'odor'],
    },
    'urinary_tract_infection': {
        'name': 'Urinary Tract Infection (UTI)',
        'description': 'Bacterial infection of the urinary system causing painful urination',
        'urgency': 'soon',
        'symptoms': {
            'urinary': ['painful urination', 'frequent urination', 'burning sensation'],
            'general': ['lower abdominal pain', 'cloudy urine'],
        },
        'keyword_priority': ['urinary', 'pain'],
    },
    'menstrual_irregularity': {
        'name': 'Menstrual Irregularity',
        'description': 'Irregular or delayed menstrual cycles',
        'urgency': 'selfcare',
        'symptoms': {
            'menstrual': ['delayed period', 'irregular cycles', 'heavy bleeding'],
        },
        'keyword_priority': ['menstrual'],
    },
    'stis_initial': {
        'name': 'Possible STI Symptoms',
        'description': 'Initial symptoms that may indicate a sexually transmitted infection',
        'urgency': 'emergency',
        'symptoms': {
            'general': ['pain', 'sores', 'rash'],
            'abdominal': ['pelvic pain'],
        },
        'keyword_priority': ['general', 'abdominal'],
        'always_urgent': True,
    },
}


def initialize_condition_groups():
    """Initialize the condition groups in the database"""
    for code, data in CONDITION_GROUPS.items():
        group, created = ConditionGroup.objects.get_or_create(
            name=data['name'],
            defaults={
                'description': data['description'],
                'urgency_default': data['urgency'],
            }
        )
        # Add keyword matches for each symptom type
        for symptom_type, keywords in data['symptoms'].items():
            match, cm_created = ConditionSymptomMatch.objects.get_or_create(
                condition=group,
                symptom_type=symptom_type,
                defaults={
                    'keyword_match': ','.join(keywords),
                }
            )


def run_assessment(symptom_report):
    """
    Run the rule-based assessment on a symptom report.
    
    Returns a dict with:
    - possible_conditions: list of matching condition dicts
    - urgency: Emergency / See a provider soon / Self-care
    - next_step: recommended next action
    """
    from .models import AssessmentResult
    
    # Collect all matching conditions
    matches = []
    urgency_levels = []
    
    # Get the symptom type from the report
    symptom_type = symptom_report.symptom_type
    severity = symptom_report.severity
    additional_info = symptom_report.additional_info.lower()
    
    # Get all active condition groups
    active_groups = ConditionGroup.objects.filter(is_active=True)
    
    for group in active_groups:
        # Try to match symptoms
        matches_for_group = _match_condition(group, symptom_type, severity, additional_info)
        
        if matches_for_group:
            # Check if this is a STI that should always be urgent
            if group.name == 'Possible STI Symptoms' and matches_for_group.get('always_urgent', False):
                urgency_levels.append('emergency')
            else:
                urgency_levels.append(group.urgency_default or 'soon')
            
            matches.append({
                'condition': group,
                'confidence': matches_for_group.get('confidence', 0.7),
                'description': matches_for_group.get('description', group.description),
                'urgency': matches_for_group.get('urgency', group.urgency_default or 'soon'),
            })
    
    # Determine final urgency - always take the most urgent
    if 'emergency' in urgency_levels:
        final_urgency = 'Emergency'
    elif 'soon' in urgency_levels:
        final_urgency = 'See a provider soon'
    else:
        final_urgency = 'Self-care'
    
    # Determine next step
    next_step = _determine_next_step(final_urgency, matches)
    
    # Save the assessment result
    AssessmentResult.objects.create(
        user=symptom_report.user,
        report=symptom_report,
        condition_group=matches[0]['condition'] if matches else None,
        urgency=final_urgency,
        next_step=next_step,
    )
    
    return {
        'possible_conditions': matches,
        'urgency': final_urgency,
        'next_step': next_step,
    }


def _match_condition(group, symptom_type, severity, additional_info):
    """Match a condition group against the symptom report"""
    try:
        match = ConditionSymptomMatch.objects.get(
            condition=group,
            symptom_type=symptom_type
        )
        
        # Check keyword matching
        keywords = [k.strip().lower() for k in match.keyword_match.split(',')]
        
        # Check if any keywords match the user's symptoms
        matched_keywords = []
        for keyword in keywords:
            if keyword in additional_info or keyword in symptom_type:
                matched_keywords.append(keyword)
        
        confidence = len(matched_keywords) / len(keywords) if keywords else 0
        
        # Adjust confidence based on severity
        if severity >= 3:
            confidence = min(confidence + 0.2, 1.0)
        
        description = group.description
        if matched_keywords:
            description += f" (matched: {', '.join(matched_keywords[:3])})"
        
        return {
            'confidence': round(confidence, 2),
            'description': description,
        }
    except Exception:
        return None


def _determine_next_step(urgency, matches):
    """Determine the recommended next step based on assessment results"""
    if urgency == 'Emergency':
        return 'Go to the nearest emergency facility immediately. This assessment is guidance only.'
    elif urgency == 'See a provider soon':
        return 'Schedule a consultation with a healthcare provider within 24-48 hours.'
    else:
        return 'Self-care measures and monitor symptoms. Consult if symptoms worsen.'