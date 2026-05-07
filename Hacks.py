import random
import time


print("\033[92m")

chars = "0123456789ABCDEFHIJKLMNOPQRSTUVWXYZ#&*@$%"

def rain():
    try:
        while True:
            line = "".join(random.choice(chars) for _ in range(80))
            print(line)
            time.sleep(0.05) 
    except KeyboardInterrupt:
        print("\033[0m")

