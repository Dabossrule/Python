import time
import win32gui, win32con
import os
import pyautogui

def main():
    print("What would you like to do?")
    print("1. Launch Minecraft Java")
    print("2. Launch Minecraft Bedrock")
    print("3. Stop/Close Minecraft Java")
    print("4. Stop/Close Minecraft Bedrock")
    
    choice = input("Enter your choice (1/2/3/4): ")
    
    if choice == "1":
        minecraft_java()
    elif choice == "2":
        minecraft_bedrock()
    elif choice == "3":
        stop_minecraft_java()
    elif choice == "4":
        stop_minecraft_bedrock()
    else:
        print("Invalid choice! Please enter 1, 2, 3 or 4")

def minecraft_java():
    print("Launching Minecraft Java...")
    os.startfile('C:/Users/monkey/AppData/Roaming/Microsoft/Windows/Start Menu/Programs/Prism Launcher.lnk')
    time.sleep(2)
    hwnd = win32gui.GetForegroundWindow()
    win32gui.ShowWindow(hwnd, win32con.SW_MAXIMIZE)
    time.sleep(2)
    
    try:
        button_location = pyautogui.locateOnScreen('launch_button.png', confidence=0.8)
        if button_location:
            pyautogui.click(button_location)
            print("Launch button clicked!")
        else:
            print("Launch button not found!")
    except Exception as e:
        print(f"Error: {e}")

def minecraft_bedrock():
    print("Launching Minecraft Bedrock...")
    
    os.startfile('C:/XboxGames/Minecraft Launcher/Content/Minecraft.exe')
    time.sleep(2)
    hwnd = win32gui.GetForegroundWindow()
    win32gui.ShowWindow(hwnd, win32con.SW_MAXIMIZE)
    time.sleep(2)
    
    try:
        button_location = pyautogui.locateOnScreen('bed_select_button.png', confidence=0.8)
        if button_location:
            pyautogui.click(button_location)
            print("Select button clicked!")
        else:
            print("Select button not found!")
    except Exception as e:
        print(f"Error: {e}")

    try:
        button_location = pyautogui.locateOnScreen('bed_launch_button.png', confidence=0.8)
        if button_location:
            pyautogui.click(button_location)
            print("Launch button clicked!")
        else:
            print("Launch button not found!")
    except Exception as e:
        print(f"Error: {e}")

def stop_minecraft_java():
    print("Closing Minecraft...")
    try:
        
        close_button = pyautogui.locateOnScreen('close_button.png', confidence=0.8)
        if close_button:
            pyautogui.click(close_button)
            print("Closed Minecraft!")
        else:
            print("Close button not found!")
    except Exception as e:
        print(f"Error: {e}")

def stop_minecraft_bedrock():
    print("Closing Minecraft...")
    hwnd = win32gui.GetForegroundWindow()
    win32gui.ShowWindow(hwnd, win32con.SW_MAXIMIZE)
    time.sleep(2)
    try:
        
        close_button = pyautogui.locateOnScreen('close_button_bedrock.png', confidence=0.8)
        if close_button:
            pyautogui.click(close_button)
            print("Closed Minecraft!")
        else:
            print("Close button not found!")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
