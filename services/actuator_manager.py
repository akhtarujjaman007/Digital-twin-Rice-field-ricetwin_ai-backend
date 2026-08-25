from datetime import datetime, timezone
from database.database import execute
class ActuatorManager:
    def __init__(self): self.pump_state="OFF"
    def set_pump(self,state,reason="Manual command"):
        state=state.upper();
        if state not in {"ON","OFF"}: raise ValueError("Pump state must be ON or OFF")
        self.pump_state=state; now=datetime.now(timezone.utc).isoformat()
        execute("INSERT INTO actuator_events(actuator,state,reason,timestamp) VALUES(?,?,?,?)",("pump",state,reason,now))
        return self.get_state()
    def get_state(self): return {"pump":self.pump_state}
actuator_manager=ActuatorManager()
