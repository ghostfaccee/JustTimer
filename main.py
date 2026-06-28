import sys
import time
import threading
from core.core import Timer
from ui.user_interface import *
from config.config import VERSION
from database.database import DB
from utils.file_stats import export_stats

def main():
    clear_screen()
    show_header(VERSION)
    
    total_seconds = time_input()
    clear_screen()
    db = DB()
    show_header(VERSION)
    
    timer = Timer(total_seconds)
    
    running = True
    
    def draw():
        clear_screen()
        show_header(VERSION)
        
        if timer.remaining > 0:
            minutes, seconds = timer.get_time()
            show_timer(minutes, seconds)
            status = "⏸ Pause" if timer.is_paused else "▶ Active"
        else:
            show_timer(0, 0)
            status = "✅ Completed"
        
        show_commands()
        print(f"Status: {status}")
        print()
        print("> ", end='', flush=True)
    
    def on_tick(remaining: int):
        draw()
    
    def on_finish():
        db.save_session(timer.total_sec, 'completed')
        draw()
        print('\a', end='', flush=True)
    
    timer.start(now=on_tick, end=on_finish)

    def input_thread():
        nonlocal running
        while running:
            try:
                cmd = sys.stdin.readline().strip().lower()
                
                if not running:
                    break
                
                if cmd == '':
                    if timer.is_paused:
                        timer.resume()
                    else:
                        timer.pause()
                    draw()
                
                elif cmd == 'r':
                    timer.stop()
                    timer.reset()
                    draw()
                    timer.start(now=on_tick, end=on_finish)
                
                elif cmd == 's':
                    stats = db.get_stats()
                    export_stats(stats['count'], stats['total'])
                    draw()

                elif cmd == 'q':
                    timer.stop()
                    running = False
                    clear_screen()
                    show_header(VERSION)
                    db.save_session(timer.total_sec, 'cancelled')
                    break
                
                elif cmd:
                    draw()
                    
            except:
                break
    
    input_thread = threading.Thread(target=input_thread, daemon=True)
    input_thread.start()
    
    draw()
    
    try:
        while running:
            time.sleep(0.1)
    except KeyboardInterrupt:
        timer.stop()
        running = False
        clear_screen()
        show_header(VERSION)
        db.save_session(timer.total_sec, 'interrupted')
        sys.exit(0)

if __name__ == "__main__":
    main()