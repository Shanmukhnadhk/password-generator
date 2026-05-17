import random
import string

def generate_password(length):
    # Combine all character types: lowercase, uppercase, digits, and punctuation
    all_characters = string.ascii_letters + string.digits + string.punctuation
    
    # Ensure the password length is at least long enough to be secure
    if length < 4:
        print("⚠️ Warning: Passwords shorter than 8 characters are easy to crack.")
    
    # Use random.choices to pick random characters and join them into a single string
    password = ''.join(random.choices(all_characters, k=length))
    return password

def main():
    print("=========================================")
    print("      🔐 SECURE PASSWORD GENERATOR 🔐      ")
    print("=========================================")
    
    while True:
        try:
            # Ask the user for the desired password length
            user_input = input("\nEnter the desired password length (or type 'exit' to quit): ")
            
            if user_input.lower() == 'exit':
                print("Goodbye! Stay safe online. 👋")
                break
                
            password_length = int(user_input)
            
            if password_length <= 0:
                print("❌ Please enter a number greater than 0.")
                continue
            
            # Generate and display the secure password
            secure_password = generate_password(password_length)
            print(f"✨ Your Generated Password: {secure_password}")
            
        except ValueError:
            print("❌ Invalid input. Please enter a valid whole number for the length.")

if __name__ == "__main__":
    main()