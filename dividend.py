import secrets
import sys

def main():
    if len(sys.argv) != 6:
        print(f"Usage: python {sys.argv[0]} <remainder> <modulus> <bit_size> <count> <output_file>")
        print(f"Example (256-bit ECC):  python {sys.argv[0]} 3 17 256 10 output.txt")
        print(f"Example (2048-bit RSA): python {sys.argv[0]} 3 17 2048 10 output.txt")
        sys.exit(1)

    try:
        remainder = int(sys.argv[1])
        modulus = int(sys.argv[2])
        bit_size = int(sys.argv[3])
        count = int(sys.argv[4])
        output_file = sys.argv[5]
    except ValueError:
        print("Error: Remainder, modulus, bit_size, and count must be integers.")
        sys.exit(1)

    if modulus <= 0:
        print("Error: Modulus must be a positive integer greater than 0.")
        sys.exit(1)

    if bit_size <= 0 or count <= 0:
        print("Error: Bit size and count must be positive integers greater than 0.")
        sys.exit(1)

    base_a = remainder % modulus
    modulus_bits = modulus.bit_length()

    # Calculate how many bits k needs so (k * modulus) lands at the target bit_size
    k_bits = max(1, bit_size - modulus_bits)

    values = []
    for _ in range(count):
        # Generate a cryptographically secure random k with exact bit length k_bits
        k = secrets.randbits(k_bits) | (1 << (k_bits - 1))
        a = base_a + (k * modulus)
        values.append(str(a))

    with open(output_file, "w") as f:
        f.write("\n".join(values) + "\n")

if __name__ == "__main__":
    main()
