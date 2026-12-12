ALPHABET_SIZE: int = 26


def shift_char(message:str,key:int)->str:
        ciphertext: str = ""
        if "A" <= message <= "Z" :
                shifted: int = ord(message) + key
                if shifted > ord("Z"):
                    shifted -= ALPHABET_SIZE
                
        elif "a" <= message <= "z" :
                shifted: int = ord(message) + key
                if shifted > ord("z"):
                    shifted -= ALPHABET_SIZE
        else:
                shifted = message
        return chr(shifted)
        

def encrpt(message:str,key:int)->str:
        cyphertext: str 
       
        for character in message:
            shifted_text = shift_char(character,key)
            cyphertext += shifted_text 
            
        return cyphertext

def decrypt(cyphertext:str,key:int)->str:
      return encrpt(cyphertext,-key)
       
message: str = input("Message: ")
key: int = int(input("key: "))

if 0 <= key <= 25:
    cypher_text = encrpt(message,key)
    plain_text = decrypt(message,key)

    print("cyphertext: ",cypher_text )
    print("Plaintext: ",plain_text)
    assert plain_text == message, "Wrap Failed"


