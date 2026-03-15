file1 = open("demo.txt", "r")
print(file1.read())
file1.close()

file2 = open("demo.txt", "w")
file2.write("kjbfzsdhbfjhdfbvjhfd")
file2.close()

file3 = open("demo.txt", "a")
file3.write("I am Charvik.")
file3.close()