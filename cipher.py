#importing math library to perform mathematical
import math

#encryption function
def encrypt(message, key):
    #multiplying space by Key to create squre grid 
    ciphertext = [''] * key

    #looping through each coloumn and grab letter from the messsage
    for column in range(key):
        pointer = column

        #if the pointer is less than the message
        while pointer < len(message):

            #add characters into the coloumn
            ciphertext[column] += message[pointer]
            pointer += key

    #comboine and  return the results 
    return ''.join(ciphertext)


#decryption function
def decrypt(ciphertext, key):
    #divide the known number of columns by key  
    num_columns = math.ceil(len(ciphertext) / key)

    #specify number of rows by number of key 
    num_rows = key
    num_shaded_boxes = (num_columns * num_rows) - len(ciphertext)

    #plaintext value multiplied by number of columns 
    plaintext = [''] * num_columns

    column = 0
    row = 0

    # if Symbol is in the ciphertesxt
    for symbol in ciphertext:
        plaintext[column] += symbol
        column += 1

        if (column == num_columns) or (column == num_columns - 1 and row >= num_rows - num_shaded_boxes):
            column = 0
            row += 1

    return ''.join(plaintext)


message = "HELLO THIS IS A ( CIPHER"
key = 4

encrypted = encrypt(message, key)
print("Encrypted:", encrypted)

decrypted = decrypt(encrypted, key)
print("Decrypted:", decrypted)

