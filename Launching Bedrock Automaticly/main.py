import time
import win32gui, win32con
import os
import pyautogui
import psutil
import threading

stop_monitoring = False

def check_for_stop_key():
    global stop_monitoring
    stop_monitoring = True

def main():
    print("Launching Minecraft Bedrock...")
    minecraft_bedrock()

def minecraft_bedrock():

    os.startfile('C:/XboxGames/Minecraft Launcher/Content/Minecraft.exe')
    time.sleep(2)
    hwnd = win32gui.GetForegroundWindow()
    win32gui.ShowWindow(hwnd, win32con.SW_MAXIMIZE)
    time.sleep(40)
    
    try:
        button_location = pyautogui.locateOnScreen('C:/Users/pault/Desktop/Python Hacks/Tool/Launching Bedrock Automaticly/bed_select_button.png', confidence=0.8)
        if button_location:
            pyautogui.click(button_location)
            print("Select button clicked!")
        else:
            print("Select button not found!")
    except Exception as e:
        print(f"Error: {e}")
    time.sleep(2)

    try:
        button_location = pyautogui.locateOnScreen('C:/Users/pault/Desktop/Python Hacks/Tool/Launching Bedrock Automaticly/bed_launch_button.png', confidence=0.8)
        if button_location:
            pyautogui.click(button_location)
            print("Launch button clicked!")
        else:
            print("Launch button not found!")
    except Exception as e:
        print(f"Error: {e}")
    time.sleep(2)

    try:
        minecraft_window = win32gui.FindWindow(None, "Minecraft")
        if minecraft_window:
            win32gui.SetForegroundWindow(minecraft_window)
            time.sleep(1)
    except:
        pass
    time.sleep(40)

    try:
        button_location = pyautogui.locateOnScreen('C:/Users/pault/Desktop/Python Hacks/Tool/Launching Bedrock Automaticly/bedrock_play.png', confidence=0.8)
        if button_location:
            pyautogui.click(button_location)
            print("Select button clicked!")
        else:
            print("Select button not found!")
    except Exception as e:
        print(f"Error: {e}")
    time.sleep(2)

def is_minecraft_running():
#checking if running
    for proc in psutil.process_iter(['name']):
        try:
            if 'minecraft' in proc.info['name'].lower():
                return True
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
    return False

def minecraft_bedrock_auto_restart():
    global stop_monitoring
    stop_monitoring = False

    stop_thread = threading.Thread(target=check_for_stop_key, daemon=True)
    stop_thread.start()
    
    while not stop_monitoring:
        minecraft_bedrock()
        time.sleep(45)
    
        while is_minecraft_running() and not stop_monitoring:
            time.sleep(10)
        
        if stop_monitoring:
            break
 
        for i in range(300):
            if stop_monitoring:
                break
            time.sleep(1)

if __name__ == "__main__":
    main()