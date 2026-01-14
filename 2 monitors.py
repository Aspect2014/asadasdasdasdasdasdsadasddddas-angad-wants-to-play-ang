with open("Sample_File (1).txt", "r") as file:
    data=file.readlines()
    print("words in the file are")
    for line in data:
        word=line.split()
        print(word)
file.close()