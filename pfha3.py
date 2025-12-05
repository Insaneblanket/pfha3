file = open('pfha1.txt','r')
counter = 0

content = file.read()
line = content.split("\n")

for i in line:
    if i:
        counter += 1

print("The number of line is: ",counter)