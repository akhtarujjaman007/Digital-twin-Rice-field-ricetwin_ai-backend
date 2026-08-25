def build_recommendation(sensor, diagnosis, risks, prediction):
    if not sensor: return {"priority":"NONE","category":"SYSTEM","title":"Waiting for data","message":"No synchronized field data is available.","reasons":[]}
    reasons=[]
    if prediction and prediction["irrigationRequired"]:
        reasons.append(f'Predicted soil moisture after 6 hours: {prediction["after6Hours"]}%')
        return {"priority":"HIGH","category":"IRRIGATION","title":"Irrigation recommended","message":"Soil moisture is predicted to fall below the target threshold.","reasons":reasons}
    if diagnosis and str(diagnosis.get("disease","")).lower()!="healthy" and risks["diseaseRisk"]>=60:
        reasons.append(f'{diagnosis["disease"]} detected with {diagnosis.get("confidence_percent",0):.1f}% confidence')
        return {"priority":"HIGH","category":"DISEASE","title":"Field inspection recommended","message":"A high-confidence disease condition was detected. Verify affected plants and follow agronomic guidance.","reasons":reasons}
    if risks["environmentalRisk"]>=35:
        return {"priority":"MEDIUM","category":"ENVIRONMENT","title":"Monitor field conditions","message":"One or more environmental variables require attention.","reasons":[]}
    return {"priority":"LOW","category":"GENERAL","title":"Field conditions stable","message":"Current synchronized observations do not indicate an immediate intervention.","reasons":[]}
