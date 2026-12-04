import os
import shutil
import psutil
import datetime
def log_activity(event_type, details):
    with open("activity_log.txt", "a") as f:
        f.write(f"[{datetime.datetime.now()}] {event_type}: {details}\n")
        with open("activity_log.txt", "r") as f:
            print(f.read())

class ActionExecutor:
    def __init__(self):    
        self.registry={}

def register_action(self,event_type,func):
    self.registry[event_type]=func

def execute(self, event_type,payload):
    if event_type in self.registry:
        try:
            result = self.registry[event_type](payload)
            log_activity(event_type, f"Executed with payload: {payload}, Result: {result}")
        except Exception as e:
            print(f"[ActionExecutor]: Error occurred while executing action for event type {event_type}: {e}")
        return self.registry[event_type](payload)
    else:
        print(f"[ActionExecutor]: No action registered for event type: {event_type}")
        return False
def handle_cleanup(payload):
    target_dir=payload.get("path")
    if target_dir and os.path.isdir(target_dir):
        print(f"[Action]:Dynamically cleaning up target: {target_dir}")
        return True
    return False
def handle_resource_optimization(payload):
    metric = payload.get("metric")
    value = payload.get("value")
    print(f"[Action]: Optimization system resource due to high {metric} ({value})")
    return True
        