import requests
import random
from colorama import Fore
import string
import time

webhook_url = "webhook url here"

def senddiscord(usr):
    
    payload = {
        "username": usr,
        "content": f"New available user:{usr}"
    }
    pos = requests.post(webhook_url, json=payload)
    print(pos.text)

def check():
    def genshit(size=7, chars=string.ascii_uppercase + string.digits):
        return ''.join(random.choice(chars)for _ in range(size))

    u = genshit()


    payload = {
        "username": u
    }

    p = requests.post("https://discord.com/api/v9/unique-username/username-attempt-unauthed", json=payload)
    if p.status_code == 200:
        print(p.text)
        if "true" in p.text.lower():
            print("username ", u, "is taken")
            
        elif "false" in p.text.lower():
            print(u, "is valid!!")
            senddiscord(u)
    else:
        print(f"failed, status code:", p.status_code)

while True:
    check()
    time.sleep(4)
