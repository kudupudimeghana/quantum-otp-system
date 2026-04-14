import random

def generate_bits(n):
    return [random.randint(0, 1) for _ in range(n)]

def generate_bases(n):
    return [random.choice(['+', 'x']) for _ in range(n)]

def measure(bits, sender_bases, receiver_bases, eve=False):
    measured = []
    eve_bases = generate_bases(len(bits)) if eve else None

    for i in range(len(bits)):
        bit = bits[i]

        # Eve intercepts
        if eve:
            if sender_bases[i] == eve_bases[i]:
                bit = bit
            else:
                bit = random.randint(0, 1)

        # Bob measures
        if sender_bases[i] == receiver_bases[i]:
            measured.append(bit)
        else:
            measured.append(random.randint(0, 1))

    return measured

def generate_key(n=8, eve=False):
    sender_bits = generate_bits(n)
    sender_bases = generate_bases(n)
    receiver_bases = generate_bases(n)

    measured_bits = measure(sender_bits, sender_bases, receiver_bases, eve)

    key = []
    errors = 0
    total = 0

    for i in range(n):
        if sender_bases[i] == receiver_bases[i]:
            total += 1
            key.append(sender_bits[i])

            if sender_bits[i] != measured_bits[i]:
                errors += 1

    error_rate = errors / total if total > 0 else 0

    return key, sender_bits, sender_bases, receiver_bases, error_rate