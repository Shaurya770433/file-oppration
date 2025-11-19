with open("Zfile.txt", 'w') as file:
    file.write('© Nice to meet you again ')
file.close()

with open('Zfile.txt', 'r') as file:
    data = file.readlines()
    print('Words are described in point manner......')
    for line in data:
        word = line.split()
        print(word)
file.close()
