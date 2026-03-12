import os
import sys
import time
import pyautogui
import subprocess
import win32gui, win32con
from colorama import Fore, Back, Style, init

init()

def main():
    print(Fore.GREEN + "-----------------------------")
    print(Fore.GREEN + "| Welcome! Select an option |")
    print(Fore.GREEN + "| 1)  Launch Poki Games     |")
    print(Fore.GREEN + "| 2)  Launch Crazy Games    |")
    print(Fore.GREEN + "| 3)    Close Chrome        |")
    print(Fore.GREEN + "| 4)         Exit           |")
    print(Fore.GREEN + "-----------------------------")
    
    choice = input(Fore.RED + "Enter your choice (1/2/3/4): ")
    
    if choice == "1":
        print(Fore.GREEN + "Launching...")
        time.sleep(5)
        launch_poki()
    elif choice == "2":
        print(Fore.GREEN + "Launching...")
        time.sleep(5)
        launch_crazy()
    elif choice == "3":
        print(Fore.GREEN + "Launching...")
        time.sleep(5)
        stop_chrome()
    elif choice == "4":
        print(Fore.GREEN + "Exiting...")
        time.sleep(5)
        close()
    else:
        print(Fore.BLUE + "Invalid choice! Please enter 1, 2 or 3")

def launch_poki():
    print(Fore.CYAN + "Loading Poki...")
    os.startfile('C:/Program Files/Google/Chrome/Application/chrome.exe')
    time.sleep(2)
    hwnd = win32gui.GetForegroundWindow()
    win32gui.ShowWindow(hwnd, win32con.SW_MAXIMIZE)
    time.sleep(2)
    
    try:
        button_location = pyautogui.locateOnScreen('C:/Users/monkey/OneDrive/Desktop/inportant/py4e/Python/images/select_button.png', confidence=0.8)
        if button_location:
            pyautogui.click(button_location)
            print("Button clicked!")
        else:
            print("Button not found!")
    except Exception as e:
        print(f"Error: {e}")
    
    try:
        button_location = pyautogui.locateOnScreen('C:/Users/monkey/OneDrive/Desktop/inportant/py4e/Python/images/search_button.png', confidence=0.8)
        if button_location:
            pyautogui.click(button_location)
            print("Button clicked!")
        else:
            print("Button not found!")
    except Exception as e:
        print(f"Error: {e}")

    pyautogui.hotkey('ctrl', 't')

    time.sleep(1)
    pyautogui.write("https://www.poki.com", interval=0.1)
    pyautogui.press('enter')

    subprocess.run("cls", shell=True)
    main()

def launch_crazy():
    print(Fore.BLUE + "Loading Crazy Games...")
    os.startfile('C:/Program Files/Google/Chrome/Application/chrome.exe')
    time.sleep(2)
    hwnd = win32gui.GetForegroundWindow()
    win32gui.ShowWindow(hwnd, win32con.SW_MAXIMIZE)
    time.sleep(2)
    
    try:
        button_location = pyautogui.locateOnScreen('C:/Users/monkey/OneDrive/Desktop/inportant/py4e/Python/images/select_button.png', confidence=0.8)
        if button_location:
            pyautogui.click(button_location)
            print("Button clicked!")
        else:
            print("Button not found!")
    except Exception as e:
        print(f"Error: {e}")
    
    try:
        button_location = pyautogui.locateOnScreen('C:/Users/monkey/OneDrive/Desktop/inportant/py4e/Python/images/search_button.png', confidence=0.8)
        if button_location:
            pyautogui.click(button_location)
            print("Button clicked!")
        else:
            print("Button not found!")
    except Exception as e:
        print(f"Error: {e}")

    pyautogui.hotkey('ctrl', 't')

    time.sleep(1)
    pyautogui.write("https://www.crazygames.com", interval=0.1)
    pyautogui.press('enter')

    subprocess.run("cls", shell=True)
    main()

def stop_chrome():
    print(Fore.GREEN + "Finding Chrome windows...")
    time.sleep(1)
    
    def find_chrome(hwnd, windows):
        if win32gui.IsWindowVisible(hwnd):
            title = win32gui.GetWindowText(hwnd)
            if "Chrome" in title and title.strip():
                windows.append((hwnd, title))
    
    chrome_windows = []
    win32gui.EnumWindows(find_chrome, chrome_windows)
    
    if chrome_windows:
        print(Fore.YELLOW + "\nFound Chrome windows:")
        for i, (hwnd, title) in enumerate(chrome_windows, 1):
            print(Fore.CYAN + f"{i}) {title}")
        
        choice = input(Fore.GREEN + "\nWhich one to close? (enter number): ")
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(chrome_windows):
                win32gui.PostMessage(chrome_windows[idx][0], win32con.WM_CLOSE, 0, 0)
                print(Fore.GREEN + "Chrome window closed!")
            else:
                print(Fore.RED + "Invalid number!")
        except ValueError:
            print(Fore.RED + "Invalid choice! Please enter a number.")
        except Exception as e:
            print(Fore.RED + f"Error: {e}")
    else:
        print(Fore.RED + "No Chrome windows found!")
    
    time.sleep(2)
    subprocess.run("cls", shell=True)
    main()

def close():
    print(Fore.RED + "Closing...")
    time.sleep(3)
    print(Fore.RED + "Shutting Down...")
    time.sleep(10)
    sys.exit(0)

if __name__ == "__main__":
    main()
