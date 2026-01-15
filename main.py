import pywhatkit as kit
import datetime
import platform

def get_system_info():
    sys_info = platform.uname()
    return "WSL (Ubuntu)" if 'microsoft' in sys_info.release.lower() else sys_info.system

def send_scheduled_msg():
    env = get_system_info()
    print(f"[*] Environment: {env}")
    
    try:
        now = datetime.datetime.now()
        scheduled_hour = now.hour
        scheduled_minute = now.minute + 2
        
        if scheduled_minute >= 60:
            scheduled_minute -= 60
            scheduled_hour += 1

        print(f"[*] Dispatching message at {scheduled_hour}:{scheduled_minute} via {env}")

       
        kit.sendwhatmsg("+923XXXXXXXXX", " automation successfully running on WSL! ", scheduled_hour, scheduled_minute)
        print("[+] Done.")

    except Exception as e:
        print(f"[-] Error: {e}")

if __name__ == "__main__":
    send_scheduled_msg()