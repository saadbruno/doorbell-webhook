import RPi.GPIO as GPIO
import time
import requests
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
WEBHOOK_URL = f"https://api.telegram.org/bot{TOKEN}/sendMessage?chat_id={CHAT_ID}&text=Campainha+tocando!"

BUTTON_PIN = 17

# Set up GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setup(BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)

print("Listening for button presses...")

def send_webhook():
    try:
        response = requests.get(WEBHOOK_URL, timeout=1)
        print(f"Webhook sent, status code: {response.status_code}")
    except requests.RequestException as e:
        print(f"Failed to send webhook: {e}")

try:
    while True:
        if GPIO.input(BUTTON_PIN) == 0:
            print("Button pressed!")
            send_webhook()
            # wait until button is released
            while GPIO.input(BUTTON_PIN) == 0:
                time.sleep(0.01)
        time.sleep(0.1)

except KeyboardInterrupt:
    print("\nExiting...")

finally:
    GPIO.cleanup()
