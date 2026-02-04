def calculate_domain_scores(responses):
    """
    responses: list of dicts {'question_id': <id>, 'score': <0-3>}
    Returns dict of domain scores.
    """
    # This logic assumes we know the domain of each question_id.
    # For simplicity, we'll map them based on the user's provided list.
    # Q1: Mood, Q2: Anxiety, Q3: Anxiety, Q4: Sleep, Q5: Cognition,
    # Q6: Mood, Q7: Regulation, Q8: Social, Q9: Function, Q10: Duration
    
    # In a real app, we'd query the DB for domains.
    # Here's a placeholder mapping based on the order in the list.
    domain_mapping = {
        1: 'mood', 2: 'anxiety', 3: 'anxiety', 4: 'sleep', 5: 'cognition',
        6: 'mood', 7: 'regulation', 8: 'social', 9: 'function', 10: 'duration'
    }
    
    scores = {
        'mood': 0, 'anxiety': 0, 'sleep': 0, 'cognition': 0,
        'regulation': 0, 'social': 0, 'function': 0, 'duration': 0
    }
    
    for resp in responses:
        q_id = resp['question_id']
        score = resp['score']
        domain = domain_mapping.get(q_id)
        if domain:
            scores[domain] += score
            
    return scores

def get_severity(score):
    if score <= 1: return "Minimal"
    if score <= 3: return "Mild"
    if score <= 5: return "Moderate"
    return "High"

def match_patterns(domain_scores):
    patterns = []
    
    # Depressive Pattern
    if (get_severity(domain_scores['mood']) in ["Moderate", "High"] and
        get_severity(domain_scores['sleep']) in ["Mild", "Moderate", "High"] and
        get_severity(domain_scores['cognition']) in ["Mild", "Moderate", "High"]):
        # Duration check (duration >= 2, assuming 2+ weeks is score 2+)
        if domain_scores['duration'] >= 2:
            patterns.append("Elevated depressive indicators")
            
    # Anxiety Pattern
    if (get_severity(domain_scores['anxiety']) in ["Moderate", "High"] and
        get_severity(domain_scores['regulation']) in ["Moderate", "High"]): # Pseudo-clinical proxy for stress response
        if domain_scores['duration'] >= 1: # Weeks
            patterns.append("Elevated anxiety indicators")
            
    return patterns

def determine_risk_and_routing(domain_scores):
    moderate_count = sum(1 for s in domain_scores.values() if get_severity(s) == "Moderate")
    high_count = sum(1 for s in domain_scores.values() if get_severity(s) == "High")
    
    duration = domain_scores['duration'] # 0: <1wk, 1: few wks, 2: months, 3: 6+ months
    
    # Risk High
    if high_count >= 3 and duration >= 2:
        return "High", "Exit test flow → recommend professional support", None
        
    # Risk Medium
    if moderate_count >= 2 and duration >= 1:
        return "Medium", "A more focused assessment could help clarify these experiences.", "Personality Tests"
        
    # Risk Low/Readiness Check
    # Dominant Pattern Routing
    if domain_scores['cognition'] <= 1: # Clarity intact
        return "Low", "Proceed to further assessments.", "Verbal Reasoning"
    
    return "Low", "Proceed to further assessments.", "Personality Tests"
