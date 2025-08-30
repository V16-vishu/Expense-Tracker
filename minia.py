# Secret Code Generator
# Objective: Encode and Decode messages using Caesar Cipher logic
# Author: [Your Name]
# Date: [Date]

# --------------------------
# Function to encode message
# --------------------------
def encode_message(message, shift):
    result = ""
    for char in message:
        if char.isalpha():  # Only shift letters
            # Preserve case (upper/lower)
            base = ord('A') if char.isupper() else ord('a')
            # Shift with wrapping using modulo
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char  # Keep spaces/punctuation unchanged
    return result


# --------------------------
# Function to decode message
# --------------------------
def decode_message(message, shift):
    return encode_message(message, -shift)  # Reuse encode with negative shift


# --------------------------
# Menu handler
# --------------------------
def menu():
    while True:
        print("\n===== Secret Code Generator =====")
        print("1. Encode a message")
        print("2. Decode a message")
        print("3. Exit")
        
        choice = input("Enter your choice (1/2/3): ")
        
        if choice == "1":
            msg = input("Enter the message to encode: ")
            try:
                shift = int(input("Enter shift number: "))
                print("Encoded Message:", encode_message(msg, shift))
            except ValueError:
                print("Invalid shift number! Please enter an integer.")
        
        elif choice == "2":
            msg = input("Enter the message to decode: ")
            try:
                shift = int(input("Enter shift number: "))
                print("Decoded Message:", decode_message(msg, shift))
            except ValueError:
                print("Invalid shift number! Please enter an integer.")
        
        elif choice == "3":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")


# --------------------------
# Main Program
# --------------------------
if __name__ == "__main__":
    menu()