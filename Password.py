import string
import secrets

def generate_password(length, use_uppercase, use_digits, use_special):
    characters = string.ascii_lowercase
    
    if use_uppercase:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_special:
        characters += string.punctuation

    if not characters:
        characters = string.ascii_lowercase

    password = "".join(secrets.choice(characters) for _ in range(length))
    return password

def main():
    print("=== Secure Password Generator ===")

    while True:
        try:
            length = int(input("Enter the desired length of the password (minimum 4): "))
            if length < 4:
                print("For safety, please choose a length of at least 4.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid whole number.")

    print("\nConfigure Password Complexity:")
    use_uppercase = input("Include uppercase letters? (y/n): ").strip().lower() == 'y'
    use_digits = input("Include digits/numbers? (y/n): ").strip().lower() == 'y'
    use_special = input("Include special characters? (y/n): ").strip().lower() == 'y'

    generated_password = generate_password(length, use_uppercase, use_digits, use_special)
    
    print("\n" + "=" * 30)
    print(f"Generated Password: {generated_password}")
    print("=" * 30)

if __name__ == "__main__":
    main()