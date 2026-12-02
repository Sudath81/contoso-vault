ALPHABET_SIZE: int = 26
message: str = input("Message: ")
key: int = int(input("Key: "))%ALPHABET_SIZE
print(key)


def shift_char(message:str,key:int)->str:
        ciphertext: str = ""
        for character in message:
            if "A" <= character <= "Z" :
                shifted: int = ord(character) + key
                if shifted > ord("Z"):
                    shifted -= ALPHABET_SIZE
                ciphertext += chr(shifted)
            else:
                ciphertext += character
        return ciphertext
        

def unshift_char(message:str,key:int)->str:
        plaintext: str = ""
        for character in message:
            if "A" <= character <= "Z" :
                shifted: int = ord(character) - key
                if shifted < ord("A"):
                    shifted += ALPHABET_SIZE
                plaintext += chr(shifted)
            else:
                plaintext += character
        return plaintext

shifted_text: str = shift_char(message,key)
print("Ciphertext: ", shifted_text)

plaintext: str = unshift_char(shifted_text,key)
print("Plaintext: ", plaintext)
assert plaintext == message,"Decryption failed"

