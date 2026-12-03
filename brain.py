import os
import time
import threading
import psutil
from actions import ActionExecutor, handle_cleanup, handle_resource_optimization

class Brain:
    def __init__(self):
            self.executor = ActionExecutor()
            self.executor.register_action("Cleanup_folder",handle_cleanup)
            self.executor.register_action("Optimize_memory",handle_resource_optimization)
    def observe_system(self):
          while True:
                cpu = psutil.cpu_percent(interval=1)
                if cpu > 80:
                    payload = {"metric": "CPU", "value": cpu}
                    self.executor.execute("Optimize_memory", payload)
                ram = psutil.virtual_memory().percent
                if ram > 80:
                 payload = {"metric": "RAM", "value": ram}
                 self.executor.execute("Optimize_memory", payload)
                downloads_folder = os.path.expanduser("~/Downloads")
                if os.path.isdir(downloads_folder):
                     files = [f for f in os.listdir(downloads_folder) if os.path.isfile(os.path.join(downloads_folder, f))]
                     if len(files) > 15:
                            payload = {"path": downloads_folder, "count:": len(files)}
                            self.executor.execute("Cleanup_folder", payload)

                         time.sleep(30)
    def start_monitoring(self):
         t = threading.Thread(target=self.observe_system)
         t.start()
         
            
