from datetime import date

def get_crop_state(planting_date="2026-06-10", variety="BRRI dhan"):
    try: days=max(0,(date.today()-date.fromisoformat(planting_date)).days)
    except: days=0
    if days<20: stage="Seedling"
    elif days<50: stage="Tillering"
    elif days<70: stage="Panicle Initiation"
    elif days<90: stage="Flowering"
    elif days<115: stage="Grain Filling"
    else: stage="Maturity"
    return {"variety":variety,"plantingDate":planting_date,"daysAfterPlanting":days,"growthStage":stage}
