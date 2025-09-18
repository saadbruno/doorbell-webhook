# doorbell-webhook

Receive a Telegram message whenever your home doorbell rings

## Hardware Setup:

The setup will change depending on how your home intercom / doorbell system works

In my setup, my home intercom is a 10V DC when idle, and 20V DC when ringing. So my personal setup is:

- A Raspberry Pi (I'm using a RPi4b)
- An optocoupler module (I'm using [this one](https://www.amazon.com/HiLetgo-Optocoupler-Isolation-Converter-Photoelectric/dp/B0CFZGGGSY/) since it already has a resistor and whatnot)
- A 12v zener diode

Here's how it's all connected:

![Hardware Setup Diagram](setup.jpg)

If your home intercom runs in AC, you might need a full [bridge rectifier](https://www.youtube.com/watch?v=9dtPEk73X9U)

## Software Setup

- Create a Telegram bot ([More info here](https://core.telegram.org/bots/tutorial))
- Copy `.env.TEMPLATE` to `.env` and fill with your bot Token and the Chat ID you wanna post messages to
- Run the script with `python3 doorbell_webhook.py` or preferably with docker `docker compose up -d`