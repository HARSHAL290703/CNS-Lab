# Diffie-Hellman key exchange demo with a Man-In-The-Middle (MITM)
# Mirrors the logic of your C++ program

#(rohan and raj as messaging parties and pratham as intruder)

def mod_exp(base, exp, mod):
    return pow(base, exp, mod)


def demo():
    # Public parameters (example)
    p = 23  # prime
    g = 5   # generator

    # Private keys (Rohan, Raj, Pratham(MITM))
    r_rohan = 6    # Rohan's private key
    r_raj = 15     # Raj's private key
    r_pratham = 7  # Pratham's private key (MITM)

    # Public keys computed from private keys
    pub_rohan = mod_exp(g, r_rohan, p)   # Rohan's public key
    pub_raj = mod_exp(g, r_raj, p)       # Raj's public key

    # Pratham's public key that he will present to both parties (interceptor)
    pub_pratham_for_rohan = mod_exp(g, r_pratham, p)
    pub_pratham_for_raj = pub_pratham_for_rohan  # same value in this simple demo

    print("Public parameters: p =", p, ", g =", g)
    print("Private keys (kept secret): Rohan =", r_rohan, ", Raj =", r_raj, ", Pratham(MITM) =", r_pratham)
    print()
    print("Choose an option:")
    print("1. Exchange Public Keys between Rohan and Raj (Normal DH)")
    print("2. Perform Man-In-The-Middle Attack by Pratham (MITM)")
    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        # Normal exchange
        print("\n--- Normal Diffie-Hellman Exchange ---")
        print(f"Rohan's Public Key: {pub_rohan}")
        print(f"Raj's Public Key:   {pub_raj}")

        # Each computes shared secret
        S_rohan = mod_exp(pub_raj, r_rohan, p)
        S_raj = mod_exp(pub_rohan, r_raj, p)

        print(f"\nRohan computes shared secret: {S_rohan}")
        print(f"Raj computes shared secret:   {S_raj}")

        if S_rohan == S_raj:
            print("\nSecure communication established. Shared secret matches.\n")
        else:
            print("\nShared secrets do not match! Something went wrong.\n")

    elif choice == "2":
        # MITM attack
        print("\n--- MITM Attack Simulation ---")
        print(f"Rohan's Public Key (actual): {pub_rohan}")
        print(f"Raj's Public Key   (actual): {pub_raj}")

        # Pratham intercepts both public keys and replaces them with his own
        print(f"\nPratham (MITM) intercepts the exchange and sends his public key to both parties:")
        print(f"Pratham's Public Key (sent to Rohan): {pub_pratham_for_rohan}")
        print(f"Pratham's Public Key (sent to Raj):   {pub_pratham_for_raj}")

        # What Rohan and Raj compute (each thinks they are communicating with the other)
        S_rohan = mod_exp(pub_pratham_for_rohan, r_rohan, p)
        S_raj = mod_exp(pub_pratham_for_raj, r_raj, p)

        print(f"\nRohan computes shared secret with (what he thinks is Raj): {S_rohan}")
        print(f"Raj computes shared secret with (what he thinks is Rohan):   {S_raj}")

        # Pratham can compute both secrets because he knows his private key and he sees the original public keys
        S_pratham_with_rohan = mod_exp(pub_rohan, r_pratham, p)  # Pratham with Rohan
        S_pratham_with_raj = mod_exp(pub_raj, r_pratham, p)      # Pratham with Raj

        print(f"\nPratham computes shared secret with Rohan: {S_pratham_with_rohan}")
        print(f"Pratham computes shared secret with Raj:   {S_pratham_with_raj}")

        # Check whether MITM succeeded: Rohan's secret equals Pratham<->Rohan and Raj's secret equals Pratham<->Raj
        if S_rohan == S_pratham_with_rohan and S_raj == S_pratham_with_raj:
            print("\nMan-In-The-Middle attack successful. Pratham can intercept/modify messages.\n")
        else:
            print("\nMITM attack failed!\n")

    else:
        print("\nInvalid option!\n")


if __name__ == "__main__":
    demo()
