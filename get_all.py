import subprocess

def execute(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    output = result.stdout
    return output

if __name__ == '__main__':
    sorter = "\n    All User Profile     : "

    profiles = execute("netsh wlan show profiles")

    ssid = profiles.split(sorter)
    ssid.remove(ssid[0])
    ssid.remove(ssid[-1])

    for i in ssid:
        out_pass = execute(f'netsh wlan show profile "{i}" key=clear')
        word = out_pass.split("Key Content            : ")
        try:
            password = word[1].split("\n\nCost")
            print("Network:",i)
            print("Password:",password[0],"\n")
        except IndexError:
            pass
