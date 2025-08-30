import subprocess
import get_all as get

sorter = "\n    All User Profile     : "

profiles = get.execute("netsh wlan show profiles")

ssid = profiles.split(sorter)
ssid.remove(ssid[0])
ssid.remove(ssid[-1])
length = len(ssid)

for i in range(length):
    print(f"({i+1})",ssid[i])

ind = int(input("Which WiFi Profile? Enter number: ")) - 1
wifi = ssid[ind]

out_pass = get.execute(f'netsh wlan show profile "{wifi}" key=clear')
word = out_pass.split("Key Content            : ")
try:
    password = word[1].split("\n\nCost")
    print("Network:",wifi)
    print("Password:",password[0],"\n")
except IndexError:
    pass