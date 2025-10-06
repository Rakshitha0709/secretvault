# SecretVault–Local File Encryption Tool
# Author:Rakshitha R

import os
from cryptography.fernet import Fernet
# KEY MANAGEMENT
def generate_key():
    """Generate and save a new encryption key"""
    if not os.path.exists("keys"):
        os.makedirs("keys")
    key = Fernet.generate_key()
    with open("keys/secret.key", "wb") as key_file:
        key_file.write(key)
    print("Key generated and saved at keys/secret.key")

def load_key():
    try:
        return open("keys/secret.key","rb").read()
    except FileNotFoundError:
        print("No key found.Generate one first!")
        return None
#ENCRYPTION
def encrypt_file(file_path):
    key = load_key()
    if not key: return
    fernet = Fernet(key)

    with open(file_path, "rb") as file:
        data = file.read()

    encrypted = fernet.encrypt(data)
    enc_path = file_path + ".encrypted"

    with open(enc_path, "wb") as enc_file:
        enc_file.write(encrypted)

    print(f"Encrypted file created: {enc_path}")
#DECRYPTION
def decrypt_file(file_path):
    key = load_key()
    if not key: return
    fernet = Fernet(key)

    with open(file_path, "rb") as enc_file:
        encrypted_data = enc_file.read()

    decrypted = fernet.decrypt(encrypted_data)
    dec_path = file_path.replace(".encrypted", "_decrypted")

    with open(dec_path, "wb") as dec_file:
        dec_file.write(decrypted)

    print(f"Decrypted file created: {dec_path}")

def main():
    while True:
        print("\n=== SecretVault – Local File Encryption Tool ===")
        print("1. Generate new key")
        print("2. Encrypt a file")
        print("3. Decrypt a file")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            generate_key()
        elif choice == "2":
            file_path = input("Enter path of file to encrypt: ")
            encrypt_file(file_path)
        elif choice == "3":
            file_path = input("Enter path of encrypted file to decrypt: ")
            decrypt_file(file_path)
        elif choice == "4":
            print("Exiting SecretVault")
            break
        else:
            print("Invalid choice,try again.")

if __name__ == "__main__":
    main()
