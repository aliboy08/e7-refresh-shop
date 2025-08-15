import keyboard
import pyautogui

def refresh_ss():
    # pyautogui.moveTo(461, 845, .15)
    pyautogui.moveTo(413, 936, .15)
    pyautogui.click() 
    # pyautogui.moveTo(988, 636, .15)
    pyautogui.moveTo(1163, 669, .15)
    pyautogui.click()
    
keyboard.add_hotkey('space', refresh_ss)

keyboard.wait('esc')