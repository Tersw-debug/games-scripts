import time
import threading
from pynput import mouse, keyboard

mouse_controller = mouse.Controller()

enabled = threading.Event()
stop_event = threading.Event()

m_pressed = False

CLICK_INTERVAL = 0.05  # 10 clicks per second


def auto_clicker():
    while not stop_event.is_set():

        if enabled.wait(timeout=0.1):

            if stop_event.is_set():
                break

            if enabled.is_set():
                mouse_controller.click(mouse.Button.left)

                time.sleep(CLICK_INTERVAL)


def on_press(key):
    global m_pressed

    if hasattr(key, "char") and key.char and key.char.lower() == "t":

        if not m_pressed:
            m_pressed = True

            if enabled.is_set():
                enabled.clear()
                print("Auto-clicker: OFF")
            else:
                enabled.set()
                print("Auto-clicker: ON")

    elif key == keyboard.Key.down:
        enabled.clear()
        stop_event.set()
        print("Exiting...")
        return False


def on_release(key):
    global m_pressed

    if hasattr(key, "char") and key.char and key.char.lower() == "t":
        m_pressed = False


print("t = Start/Stop auto-clicking")
print("ESC = Exit")
print(f"Click interval: {CLICK_INTERVAL} seconds")

threading.Thread(target=auto_clicker, daemon=True).start()

with keyboard.Listener(
    on_press=on_press,
    on_release=on_release
) as listener:
    listener.join()