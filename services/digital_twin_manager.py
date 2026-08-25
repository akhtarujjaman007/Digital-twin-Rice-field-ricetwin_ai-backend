import asyncio, random, shutil
from datetime import datetime, timezone
from pathlib import Path
from services.disease_predictor import predict_disease_from_path
from services.risk_engine import calculate_risks
from services.growth_stage_manager import get_crop_state
from services.prediction_engine import predict_soil_moisture
from services.decision_engine import build_recommendation
from services.actuator_manager import actuator_manager
from database.database import init_db, execute, query

BASE_DIR=Path(__file__).resolve().parent.parent
SIMULATION_IMAGE_DIR=BASE_DIR/"simulation_images"; CAPTURED_IMAGE_DIR=BASE_DIR/"captured_images"
CAPTURED_IMAGE_DIR.mkdir(parents=True,exist_ok=True); SIMULATION_IMAGE_DIR.mkdir(parents=True,exist_ok=True)

class DigitalTwinManager:
 def __init__(self):
  self.sensor_data=None; self.latest_diagnosis=None; self.latest_image=None; self.last_sensor_update=None; self.last_camera_capture=None; self.image_index=0; self.running=False; self.tasks=[]
 def generate_sensor_data(self):
  now=datetime.now(timezone.utc); pump=actuator_manager.pump_state=="ON"
  previous=self.sensor_data or {}
  sm=min(100,float(previous.get("soilMoisture",random.uniform(45,75)))+(random.uniform(1,3) if pump else random.uniform(-1.2,.4)))
  w=min(100,float(previous.get("waterLevel",random.uniform(40,80)))+(random.uniform(.5,2) if pump else random.uniform(-.8,.3)))
  self.sensor_data={"temperature":round(random.uniform(24,36),2),"humidity":round(random.uniform(55,92),2),"soilMoisture":round(max(0,sm),2),"waterLevel":round(max(0,w),2),"lightIntensity":round(random.uniform(300,1000),2),"timestamp":now.isoformat()}
  self.last_sensor_update=now
  s=self.sensor_data; execute("INSERT INTO sensor_readings(temperature,humidity,soil_moisture,water_level,light_intensity,timestamp) VALUES(?,?,?,?,?,?)",(s["temperature"],s["humidity"],s["soilMoisture"],s["waterLevel"],s["lightIntensity"],s["timestamp"]))
  self._store_risk(); return s
 def get_simulation_images(self):
  return sorted([x for x in SIMULATION_IMAGE_DIR.iterdir() if x.is_file() and x.suffix.lower() in {".jpg",".jpeg",".png",".webp"}])
 async def capture_and_predict(self):
  images=self.get_simulation_images()
  if not images: return None
  src=images[self.image_index%len(images)]; self.image_index+=1; stamp=datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S_%f")
  dst=CAPTURED_IMAGE_DIR/f"esp32_capture_{stamp}{src.suffix.lower()}"; shutil.copy2(src,dst)
  pred=predict_disease_from_path(dst); self.latest_image=f"/captured-images/{dst.name}"; self.last_camera_capture=datetime.now(timezone.utc)
  self.latest_diagnosis={**pred,"is_healthy":str(pred["disease"]).lower().strip()=="healthy","image":self.latest_image,"timestamp":self.last_camera_capture.isoformat()}
  execute("INSERT INTO disease_predictions(disease,confidence,image,timestamp) VALUES(?,?,?,?)",(pred["disease"],pred["confidence"],self.latest_image,self.last_camera_capture.isoformat())); self._store_risk(); return self.latest_diagnosis
 def _store_risk(self):
  r=calculate_risks(self.sensor_data,self.latest_diagnosis); execute("INSERT INTO risk_history(environmental_risk,disease_risk,combined_risk,risk_level,timestamp) VALUES(?,?,?,?,?)",(r["environmentalRisk"],r["diseaseRisk"],r["combinedRisk"],r["riskLevel"],datetime.now(timezone.utc).isoformat()))
 async def sensor_loop(self):
  while self.running: self.generate_sensor_data(); await asyncio.sleep(10)
 async def camera_loop(self):
  await self.capture_and_predict()
  while self.running: await asyncio.sleep(7200); await self.capture_and_predict()
 async def start(self):
  if self.running:return
  init_db(); self.running=True; self.generate_sensor_data(); self.tasks=[asyncio.create_task(self.sensor_loop()),asyncio.create_task(self.camera_loop())]
 def stop(self):
  self.running=False
  for t in self.tasks:t.cancel()
 def get_state(self):
  risks=calculate_risks(self.sensor_data,self.latest_diagnosis); pred=predict_soil_moisture(self.sensor_data,actuator_manager.pump_state=="ON"); rec=build_recommendation(self.sensor_data,self.latest_diagnosis,risks,pred)
  now=datetime.now(timezone.utc); age=(now-self.last_sensor_update).total_seconds() if self.last_sensor_update else 999999; sync="SYNCHRONIZED" if age<30 else "DELAYED" if age<120 else "OFFLINE"
  return {"online":True,"zoneId":"zone_1","timestamp":now.isoformat(),"synchronizationStatus":sync,"sensorData":self.sensor_data,"cropState":get_crop_state(),"latestDiagnosis":self.latest_diagnosis,"latestImage":self.latest_image,"riskState":risks,"predictionState":pred,"recommendation":rec,"actuatorState":actuator_manager.get_state(),"lastSensorUpdate":self.last_sensor_update.isoformat() if self.last_sensor_update else None,"lastCameraCapture":self.last_camera_capture.isoformat() if self.last_camera_capture else None}
 def history(self,limit=100):
  return {"sensors":query("SELECT * FROM sensor_readings ORDER BY id DESC LIMIT ?",(limit,))[::-1],"diseases":query("SELECT * FROM disease_predictions ORDER BY id DESC LIMIT ?",(limit,))[::-1],"risks":query("SELECT * FROM risk_history ORDER BY id DESC LIMIT ?",(limit,))[::-1],"actuators":query("SELECT * FROM actuator_events ORDER BY id DESC LIMIT ?",(limit,))[::-1]}

digital_twin_manager=DigitalTwinManager()
