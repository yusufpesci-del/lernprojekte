import re
import sys

def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    if not isinstance(ip, str):
        return False
        
    pattern = r"^([0-9]{1,3}\.){3}[0-9]{1,3}$"
    if re.fullmatch(pattern, ip) is None:
        return False

    for teil in ip.split("."):
        if int(teil) > 255:
            return False
        if teil.startswith("0") and len(teil) > 1:
            return False
    return True
if __name__ == "__main__":
    main()