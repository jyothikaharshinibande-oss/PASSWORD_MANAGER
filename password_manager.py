import hashlib
import os
import getpass

MASTER_FILE = "master.key"
DATA_FILE = "passwords.txt"

# ---------- SECURITY FUNCTIONS ----------

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def set_master_password():
    print("🔐 Set Master Password")
    password = getpass.getpass("Create master password: ")
    confirm = getpass.getpass("Confirm master password: ")

    if password != confirm:
        print("❌ Passwords do not match")
        return set_master_password()

    with open(MASTER_FILE, "w") as f:
        f.write(hash_password(password))

    print("✅ Master password set successfully!")

def verify_master_password():
    password = getpass.getpass("Enter master password: ")

    with open(MASTER_FILE, "r") as f:
        stored_hash = f.read()

    return hash_password(password) == stored_hash

# ---------- PASSWORD STORAGE ----------

def add_password():
    website = input("Website/App name: ")
    username = input("Username: ")
    password = getpass.getpass("Password: ")

    with open(DATA_FILE, "a") as f:
        f.write(f"{website} | {username} | {password}\n")

    print("✅ Password saved!")

def view_passwords():
    if not os.path.exists(DATA_FILE):
        print("❌ No passwords stored yet.")
        return

    print("\n🔐 Saved Passwords:")
    print("-" * 30)

    with open(DATA_FILE, "r") as f:
        for line in f:
            website, username, password = line.strip().split(" | ")
            print(f"Website: {website}")
            print(f"Username: {username}")
            print(f"Password: {password}")
            print("-" * 30)

# ---------- MAIN MENU ----------

def main_menu():
    while True:
        print("\n📌 PASSWORD MANAGER")
        print("1. Add Password")
        print("2. View Passwords")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_password()
        elif choice == "2":
            view_passwords()
        elif choice == "3":
            print("👋 Exiting Password Manager")
            break
        else:
            print("❌ Invalid choice")

# ---------- PROGRAM START ----------

def main():
    print("=== PASSWORD MANAGER ===")

    if not os.path.exists(MASTER_FILE):
        set_master_password()

    if verify_master_password():
        print("✅ Access Granted")
        main_menu()
    else:
        print("❌ Wrong master password")

if __name__ == "__main__":
    main()
