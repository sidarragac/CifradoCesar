def ceasar_cipher(text: str, key: int) -> str:
    result = ""
    for char in text:
        if char.isalpha():
            if char.islower():
                result += chr((ord(char) - ord('a') + key) % 26 + ord('a'))
            else:
                result += chr((ord(char) - ord('A') + key) % 26 + ord('A'))
        else:
            result += char
    return result


if '__main__' == __name__:
    text_string = input("Enter a string: ")
    key = input("Enter a key: ")

    print("Original String:", text_string)
    print("Key:", key)

    encrypted_text = ceasar_cipher(text_string, int(key))
    print("Encrypted String:", encrypted_text)