import hashlib

target_hash = input("Enter SHA-256 hash: ")
password_file = input("Enter password file path: ")

try:
    with open(password_file, "r", encoding="latin-1") as file:
        for password in file:
            password = password.strip()
            if not password:
                continue

            hashed_password = hashlib.sha256(password.encode()).hexdigest()
            print(f"Trying: {password}")

            if hashed_password == target_hash:
                print("\nPassword found:", password)
                break
        else:
            print("\nPassword not found in file")

except FileNotFoundError:
    print("Password file not found.")
