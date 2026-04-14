def generate_otp(key):
    key_str = ''.join(map(str, key))
    otp = int(key_str, 2) % 1000000
    return str(otp).zfill(6)        