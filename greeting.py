#!/usr/bin/env python3
"""
A simple greeting script that demonstrates basic Python concepts.
"""

def main():
    # Get the user's name
    name = input("What is your name? ")

    # Create a personalized greeting
    greeting = f"Hello, {name}! Welcome to Python programming!"

    # Print the greeting
    print(greeting)
    print("Have two great day!")

# This ensures main() only runs when the script is executed directly
if __name__ == "__main__":
    main()
