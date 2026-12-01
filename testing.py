# Predefined substitution mapping
substitution_key = {
'A': 'Q', 'B': 'W', 'C': 'E', 'D': 'R', 'E': 'T',
'F': 'Y', 'G': 'U', 'H': 'I', 'I': 'O', 'J': 'P',
'K': 'A', 'L': 'S', 'M': 'D', 'N': 'F', 'O': 'G',
'P': 'H', 'Q': 'J', 'R': 'K', 'S': 'L', 'T': 'Z',
'U': 'X', 'V': 'C', 'W': 'V', 'X': 'B', 'Y': 'N',
'Z': 'M', ' ': ' '
}
# Create reverse mapping
reverse_substitution_key = {}
for key, value in substitution_key.items():
 reverse_substitution_key[value] = key
# Encryption function
def encrypt(plaintext):
 encrypted = ""
 for char in plaintext.upper():
  if char in substitution_key:
    encrypted += substitution_key[char]
  else:
    encrypted += char
 return encrypted
# Decryption function
def decrypt(ciphertext):
 decrypted = ""
 for char in ciphertext:
   if char in reverse_substitution_key:
    decrypted += reverse_substitution_key[char]
   else:
    decrypted += char
 return decrypted
# Main program
plaintext = "HELLO WORLD"
ciphertext = encrypt(plaintext)
decrypted_text = decrypt(ciphertext)
print("Original message:", plaintext)
print("Encrypted message:", ciphertext)
print("Decrypted message:", decrypted_text)