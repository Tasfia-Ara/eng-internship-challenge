# specifications: output - all upper case, no spaces, the letter X, or special characters
# playfair cipher
# table - 5*5 table (25 alphabets) --> i.e generate key square
# intiial alphabets in the key square --? unique alphabets of the key in the order in which they appear
# depends on a specific key given 

# key = SUPERSPY
import string

def generate_table_and_digram(plaintext):
    keyword = ["S", "U", "P", "E", "R", "S", "P", "Y"]
    matrix = [[], [], [], [], []]
    final_list = []
    for letter in keyword:
        if letter not in final_list:
            final_list.append(letter)
    for alphabet in string.ascii_uppercase:
        if alphabet not in final_list and alphabet != "J":
            final_list.append(alphabet)
    matrix = [final_list[i:i+5] for i in range(0, len(final_list), 5)]
    digrams = []
    # if len(plaintext) % 2 != 0:
    #     plaintext += "X"
    for i in range(0, len(plaintext)-1, 2):
        digrams.append(plaintext[i]+plaintext[i+1])

    print(matrix)
    print(digrams)
    return matrix, digrams

def decode(plaintext):
    matrix, digrams = generate_table_and_digram(plaintext)
    final_string = ""
    # decryption rules:
    for i in range(len(digrams)):
        
        first = digrams[i][0]
        second = digrams[i][1]
        first_pos, second_pos = find_position(matrix, first, second)
        if first_pos[0] == second_pos[0]:
            # same row, shift left by one and record the value
            final_string += (matrix[first_pos[0]][(first_pos[1]-1)%5])
            final_string += (matrix[second_pos[0]][(second_pos[1]-1)%5])

        elif first_pos[1] == second_pos[1]: # columns are the same
            final_string += (matrix[(first_pos[0]-1)%5][first_pos[1]])
            final_string += (matrix[(second_pos[0]-1)%5][second_pos[1]])
        else: # different row, different column
            final_string += matrix[first_pos[0]][second_pos[1]]
            final_string += matrix[second_pos[0]][first_pos[1]]
    final_string = final_string.replace('X', '')
    return final_string

            
            
def find_position(matrix, first, second):
    first_pos = []
    second_pos = []
    for i in range(len(matrix)):
        for j in range(len(matrix)):
            if matrix[i][j] == first:
                first_pos.append(i)
                first_pos.append(j)
            elif matrix[i][j] == second:
                second_pos.append(i)
                second_pos.append(j)
    return first_pos, second_pos


generate_table_and_digram("HELLOWORLD")
print(decode("UE")) # SP
print(decode("YF")) # SY
print(decode("AI")) # CG

    


