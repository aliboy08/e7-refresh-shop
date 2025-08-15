import subprocess
import keyboard

print('running...')
process = subprocess.Popen(['python', 'v2.py'])

def stop():
    print('stop')
    process.terminate()

keyboard.add_hotkey('esc', stop)
keyboard.wait('esc')