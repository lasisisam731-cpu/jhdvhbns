def ascii_value_checker():


    print("=" * 50)
    print("ASCII VALUE CHECKER - Secret Code Revealer")
    print("=" * 50)
    
    user_input = input("\nEnter text to reveal ASCII codes: ")
    
    print("\n" + "-" * 50)
    print("CHARACTER | ASCII CODE | HEX CODE")
    print("-" * 50)
    
    for char in user_input:
        ascii_code = ord(char)
        hex_code = hex(ascii_code)
        print(f"   '{char}'    |    {ascii_code:3d}    | {hex_code}")
    
    print("-" * 50)
    

    total_codes = [ord(c) for c in user_input]
    print(f"\nTotal characters: {len(user_input)}")
    print(f"Sum of ASCII codes: {sum(total_codes)}")
    print(f"Average ASCII code: {sum(total_codes) / len(user_input):.2f}")
    print("=" * 50)


def reverse_ascii_checker():
    """
    Reverse function - convert ASCII codes back to characters.
    """
    print("\n" + "=" * 50)
    print("REVERSE ASCII CHECKER - Code to Character")
    print("=" * 50)
    
    try:
        ascii_input = input("\nEnter ASCII codes (space-separated): ")
        codes = [int(code) for code in ascii_input.split()]
        
        print("\nASCII CODE | CHARACTER")
        print("-" * 50)
        
        result_chars = []
        for code in codes:
            if 0 <= code <= 127:
                char = chr(code)
                result_chars.append(char)
                print(f"    {code:3d}    |    '{char}'")
            else:
                print(f"    {code:3d}    |    [Invalid ASCII]")
        
        print("-" * 50)
        print(f"\nDecoded message: {''.join(result_chars)}")
        print("=" * 50)
    except ValueError:
        print("Error: Please enter valid ASCII codes separated by spaces.")


if __name__ == "__main__":
    while True:
        print("\n" + "=" * 50)
        print("MAIN MENU")
        print("=" * 50)
        print("1. Check ASCII values of characters")
        print("2. Convert ASCII codes to characters")
        print("3. Exit")
        print("=" * 50)
        
        choice = input("\nSelect option (1-3): ")
        
        if choice == "1":
            ascii_value_checker()
        elif choice == "2":
            reverse_ascii_checker()
        elif choice == "3":
            print("\nExiting ASCII Value Checker. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")
