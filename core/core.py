import time
import threading
from typing import Optional, Callable

class Timer:
    
    def __init__(self, seconds: int):
        self.total_sec = seconds
        self.remaining = seconds
        self.is_running = False
        self.is_paused = False
        self.thread: Optional[threading.Thread] = None
        self.callback: Optional[Callable] = None
        self.lock = threading.Lock()
    
    def start(self, now: Optional[Callable] = None, end: Optional[Callable] = None):
        with self.lock:
            if self.is_running:
                return
            
            self.is_running = True
            self.is_paused = False
            self.callback = end

        def _run():
            while self.is_running and self.remaining > 0:
                if not self.is_paused:
                    time.sleep(1)
                    with self.lock:
                        if self.is_running:
                            self.remaining -= 1
                            if now:
                                now(self.remaining)
                else:
                    time.sleep(0.1)
            
            with self.lock:
                if self.remaining == 0 and self.callback and self.is_running:
                    self.is_running = False
                    self.callback()
        
        self.thread = threading.Thread(target=_run, daemon=True)
        self.thread.start()
    
    def stop(self):
        with self.lock:
            self.is_running = False
    
    def pause(self):
        with self.lock:
            self.is_paused = True
    
    def resume(self):
        with self.lock:
            self.is_paused = False
    
    def reset(self):
        with self.lock:
            self.remaining = self.total_sec
            self.is_running = False
            self.is_paused = False
    
    def get_time(self) -> tuple:
        minutes = self.remaining // 60
        seconds = self.remaining % 60
        return minutes, seconds