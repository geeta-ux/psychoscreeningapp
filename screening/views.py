from django.shortcuts import render, redirect
from .models import ScreeningQuestion, ScreeningResult
from .logic import calculate_domain_scores, match_patterns, determine_risk_and_routing
import json

def lander(request):
    """
    Landing page for the screening tool.
    """
    count = ScreeningResult.objects.count()
    return render(request, 'screening/lander.html', {'count': count})

def screening_questionnaire(request):
    if request.method == 'POST':
        responses = []
        for key, value in request.POST.items():
            if key.startswith('q_'):
                q_id = int(key.split('_')[1])
                responses.append({'question_id': q_id, 'score': int(value)})
        
        domain_scores = calculate_domain_scores(responses)
        risk_level, message, route = determine_risk_and_routing(domain_scores)
        patterns = match_patterns(domain_scores)
        
        result = ScreeningResult.objects.create(
            session_id=request.session.session_key or 'anonymous',
            domain_scores=domain_scores,
            risk_level=risk_level,
            recommendation=f"{message} (Patterns: {', '.join(patterns)})"
        )
        
        return render(request, 'screening/results.html', {
            'risk_level': risk_level,
            'message': message,
            'route': route,
            'patterns': patterns
        })

    questions = ScreeningQuestion.objects.prefetch_related('choices').order_by('order')
    return render(request, 'screening/questionnaire.html', {'questions': questions})
