import random
import string

"""code encryption and decription program"""

chars = string.ascii_letters + string.punctuation + string.digits + ' '
chars = list(chars)
keys = list.copy(chars)
random.shuffle(keys)
#print(f"Chars: {chars}")
#print(f"Keys: {keys}")

original_text = input("Insert a text to encrypt:  ")
encoded_text = ''
for letter in original_text:
    index = chars.index(letter)
    encoded_text += keys[index]

print()
print(f"Your text: {original_text}")
print(f"Encoded text: {encoded_text}")
print()

while True:
    decode = input("Would you like to decode it back? y or n:  ").lower()
    if decode not in ('y', 'n'):
        print("Enter only y or n.")
        continue
    if decode == 'y':
        encoded_text = input("Please copy and paste you encoded text here:  ")
        decoded_text = ''
        for letter in encoded_text:
            index = keys.index(letter)
            decoded_text += chars[index]
        print()
        print(f"You entered {encoded_text}")
        print(f"The decoded text is {decoded_text}")
        break
    else:
        print("Goodbye then, have a nice day!")
        break