# bulb.py
# Controls a Yeelight smart bulb over the local network from Kali Linux.
#
# Written by our team during the NSLC Cybersecurity program (Johns Hopkins, Summer 2024).
# Copied line by line from the screenshots in our presentation. The only changes are
# these comments and small fixes so the ASCII art runs on new Python versions.
#
# Needs: pip install yeelight
# The bulb's "LAN Control" setting must be on in the Yeelight app.
# Only run this against a bulb you own or have permission to test.

from yeelight import Bulb
import random

bulb_ip = "192.168.43.8"   # lab bulb's IP address (we found it in the Yeelight app)
bulb = Bulb(bulb_ip)
rand = random.randint(1,10)
def bulbControl():
    on = input("do you want the lightbulb on or off? 1 for on and 0 for off\n")
    if on == "1":
        bulb.turn_on()
    elif on == "0":
        bulb.turn_off()
if(1 == 1):
    print(r"""
          ___
     .-"`     `"-.
   .'             '.
  /                 \
 /  #                \
| #                   |
|                     |
;       .-~~~-.       ;
 ;      )     (      ;
  \    (       )    /
   \    \     /    /
    \    )   (    /
     |   |   |   |
     |___|___|___|
     {===========}
     }==========={
     {===========}
     }==========={
     {===========}
      `""u""`
""")
print("Welcome to the bulb type help for help")
while(True):
    inp = input()
    if(inp == "exit"):
        break
    elif(inp == "toggle"):
        bulb.toggle()
    elif(inp == "help"):
        print("""type exit to leave\ntype toggle to toggle the light
bulbControl to turn on or off\nsetColor to change the rgb value
setBrightness to set the brightness level""")
    elif(inp == "bulbControl"):
        bulbControl()
    elif(inp == "setColor"):
        red = int (input("What red value do you want? 0-255\n"))
        green = int (input("What green value do you want? 0-255\n"))
        blue = int (input("What blue value do you want? 0-255\n"))
        bulb.set_rgb(red,green,blue)
    elif(inp == "setBrightness"):
        bright =int (input("What percent do you want to set the bightness level too?\n"))
        bulb.set_brightness(bright)
    else:
        print("Invalid input")
