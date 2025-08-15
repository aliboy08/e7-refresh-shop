import pyautogui
import time
import keyboard

def refresh():
    pyautogui.moveTo(413, 936, .15)
    pyautogui.click()
    pyautogui.moveTo(1163, 669, .15)
    pyautogui.click()

def scroll():
    pyautogui.moveTo(1200, 520, .15)
    pyautogui.scroll(-800)

def buy(pos):
    x = pos.left + 800
    y = pos.top + 85
    pyautogui.moveTo(x, y, .15)
    pyautogui.click()
    confirm()
    time.sleep(.5)

def confirm():
    pyautogui.moveTo(1164, 724, .15)
    pyautogui.click()

def scan(region):

    try:
        bm = pyautogui.locateOnScreen('images/bm.png', confidence=0.9, region=region)
        buy(bm)
        print('bookmark')
    except: pass

    try:
        mystic = pyautogui.locateOnScreen('images/mystic.png', confidence=0.9, region=region)
        buy(mystic)
        print('mystic')
    except: pass


def run():
        
    entire_screen = (700, 100, 1000, 900)
    bottom_part = (873,648,980,361)

    scan(entire_screen)
    scroll()
    scan(bottom_part)
    refresh()

    time.sleep(1)


try:
    while True:
        run()
except KeyboardInterrupt:
    pass