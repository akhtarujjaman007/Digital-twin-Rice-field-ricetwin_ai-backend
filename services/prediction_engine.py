def predict_soil_moisture(sensor, pump_on=False):
    if not sensor: return None
    current=float(sensor["soilMoisture"]); t=float(sensor["temperature"]); h=float(sensor["humidity"])
    hourly_loss=max(.2, .35 + max(0,t-28)*.08 - max(0,h-70)*.01)
    if pump_on: hourly_loss=-2.0
    def p(hours): return round(max(0,min(100,current-hourly_loss*hours)),2)
    return {"current":round(current,2),"after1Hour":p(1),"after3Hours":p(3),"after6Hours":p(6),"model":"Rule-based prototype","irrigationRequired":p(6)<35}
