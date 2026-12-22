import re
import sys

def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    if not isinstance(ip, str):
        return False
        
    pattern = r"^([0-9]{1,3}\.){3}[0-9]{1,3}$"
    # pattern = r"^(0|[1-9]\d?|1\d{2}|2[0-4]\d|25[0-5])\.(0|[1-9]\d?|1\d{2}|2[0-4]\d|25[0-5])\.(0|[1-9]\d?|1\d{2}|2[0-4]\d|25[0-5])\.(0|[1-9]\d?|1\d{2}|2[0-4]\d|25[0-5])$"
    if re.fullmatch(pattern, ip) is None:
        return False
    
    return True