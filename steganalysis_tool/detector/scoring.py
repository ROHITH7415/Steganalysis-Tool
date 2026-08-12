def risk_label(score):
    if score < 30:
        return "Low"
    if score < 60:
        return "Medium"
    if score < 80:
        return "High"
    return "Very High"

def clamp(value, low=0.0, high=100.0):
    return max(low, min(high, float(value)))

def combine_scores(*scores):
    valid = [float(x) for x in scores if x is not None]
    return clamp(sum(valid) / len(valid)) if valid else 0.0
