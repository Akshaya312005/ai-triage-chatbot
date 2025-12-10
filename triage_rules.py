# triage_rules.py
def triage_rule(age, hr, spo2, temp_c, rr, chest_pain, breathlessness, comorbidity, fever_flag=None):
    """
    Returns: (triage_level, reasons_list)
    triage_level in ["Emergency","Urgent","Priority","Non-urgent"]
    """
    reasons = []
    # Emergency: very low SpO2
    if spo2 is not None and spo2 < 90:
        reasons.append("SpO2 < 90")
        return "Emergency", reasons
    # Emergency: chest pain + breathlessness
    if chest_pain == 1 and breathlessness == 1:
        reasons.append("Chest pain + Breathlessness")
        return "Emergency", reasons
    # Urgent: physiological derangements
    if spo2 is not None and spo2 < 94:
        reasons.append("SpO2 90-93")
    if hr is not None and hr > 120:
        reasons.append("HR > 120")
    if temp_c is not None and temp_c >= 39.0:
        reasons.append("Temp >= 39C")
    if rr is not None and rr > 30:
        reasons.append("RR > 30")
    if reasons:
        return "Urgent", reasons
    # Priority: fever or comorbidity
    if (temp_c is not None and temp_c >= 37.5) or comorbidity == 1:
        r = []
        if temp_c is not None and temp_c >= 37.5:
            r.append("Fever >=37.5C")
        if comorbidity == 1:
            r.append("Comorbidity present")
        return "Priority", r
    # Otherwise Non-urgent
    return "Non-urgent", ["No high-risk criteria met"]


# Quick CLI demo if run directly
if __name__ == "__main__":
    sample = {"age":65,"hr":110,"spo2":88,"temp_c":37.8,"rr":24,"chest_pain":1,"breathlessness":1,"comorbidity":1}
    level, reasons = triage_rule(**sample)
    print("Triage Level:", level)
    print("Reasons:", reasons)
