def calculate_environmental_risk(s):
    if not s: return 0.0
    risk=0.0
    t,h,sm,w=s["temperature"],s["humidity"],s["soilMoisture"],s["waterLevel"]
    risk += 25 if t>=38 else 15 if t>32 else 0
    risk += 25 if h>90 else 15 if h>80 else 0
    risk += 25 if sm<=30 else 15 if sm<45 else 0
    risk += 25 if w<=20 else 15 if w<35 else 0
    return max(0.0,min(100.0,risk))

def calculate_disease_risk(d):
    if not d: return 0.0
    c=float(d.get("confidence_percent",float(d.get("confidence",0))*100))
    return max(0.0,min(100.0,100-c if str(d.get("disease","")).lower().strip()=="healthy" else c))

def calculate_risks(sensor, diagnosis):
    e=calculate_environmental_risk(sensor); d=calculate_disease_risk(diagnosis); combined=.4*e+.6*d
    level="Low" if combined<35 else "Moderate" if combined<70 else "High"
    return {"environmentalRisk":round(e,2),"diseaseRisk":round(d,2),"combinedRisk":round(combined,2),"riskLevel":level}
