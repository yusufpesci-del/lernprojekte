from numb3rs import validate

def test_valid_ipv4_addresses():
    assert validate("192.168.0.1") == True
    assert validate("10.0.0.1") == True
    assert validate("173.16.254.1") == True

def test_invalid_ipv4_addresses():
    assert validate("256.255.255.255") == False
    assert validate("192.168.001.1") == False
    assert validate("192.168.1.1.1") == False
    assert validate("192.168") == False
    assert validate("192.168.1") == False
    assert validate("255.255.255.256") == False 