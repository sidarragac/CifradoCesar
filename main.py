upper_case_ceasar = lambda char, key: chr((ord(char) - ord('A') + key) % 26 + ord('A'))

lower_case_caesar = lambda char, key: chr((ord(char) - ord('a') + key) % 26 + ord('a'))

def ceasar_cipher(text: str, key: int) -> str:
    result = ""
    for char in text:
        if char.isalpha():
            if char.islower():
                result += lower_case_caesar(char, key)
            else:
                result += upper_case_ceasar(char, key)
        else:
            result += char
    return result

def ceasar_descipher(text: str, key: int) -> str:
    result = ""
    key = 26 - key
    for char in text:
        if char.isalpha():
            if char.islower():
                result += lower_case_caesar(char, key)
            else:
                result += upper_case_ceasar(char, key)
        else:
            result += char
    return result

if '__main__' == __name__:
    text_string = input("Enter a string: ")
    key = int(input("Enter a key: "))

    print("Original String:", text_string)
    print("Key:", key)

    encrypted_text = ceasar_cipher(text_string, key)
    print("Encrypted String:", encrypted_text)

    decrypted_text = ceasar_descipher(encrypted_text, key)
    print("Decrypted String:", decrypted_text)