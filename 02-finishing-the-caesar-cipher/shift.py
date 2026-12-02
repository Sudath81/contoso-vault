# output: "print"
# input: "input" (default: string)
ALPHABET_SIZE: int = 26
message: str = input("Message: ")
key: int = int(input("Key: "))

# print(type(message))
# print(type(key))

# 'str' -> STRING (words)
# 'int' -> INTEGER (whole numbers)

ciphertext: str = ""

for character in message:
    if "A" <= character <= "Z" or "a" <= character <= "z":
        shifted = ord(character) + key
        if shifted > ord("Z"):
            shifted -= ALPHABET_SIZE
        ciphertext += chr(shifted)
        
    else:
        ciphertext += character
print("Ciphertext: ", ciphertext)
plaintext: str = ""
for character in ciphertext:
    if "A" <= character <= "Z" or "a" <= character <= "z":
        shifted = ord(character) - key
        if shifted < ord("A"):
            shifted += ALPHABET_SIZE
        plaintext += chr(shifted)
    else:
        plaintext += character

print("Plaintext: ", plaintext)
assert plaintext == message,"Decryption failed"

# message = "UPDATE"

# "U" -> "X"
# "P" -> "S"
# "D" -> "G"
# "A" -> "D"
# "T" -> "W"
# "E" -> "H"

# "" -> "" + "X" -> "X"
# "X" -> "X" + "S" -> "XS"
# "XSG"
# "XSGD"
