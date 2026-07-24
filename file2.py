for i in range (5,0,-1):
    for j in range (i):
        print ("*", end=" ")
    print()
for i in range (6):
    for j in range (i):
        print ("*", end=" ")
    print()





#lets create a right angle triangle using for loop
for i in range (6):
    for j in range (i):
        print ("*", end=" ")
    print()



#lets create a left angle triangle using for loop
for i in range (6):
    for j in range (6-i):
        print (" ", end=" ")
    for k in range (i):
        print ("*", end=" ")
    print()


#lets create a pyramid using for loop

for i in range (6):
    for j in range (6-i):
        print (" ", end=" ")
    for k in range (i):
        print ("*", end=" ")
    for l in range (i-1):
        print ("*", end=" ")
    print()


#lets create a diamond using for loop
for i in range (6):
    for j in range (6-i):
        print (" ", end=" ")
    for k in range (i):
        print ("*", end=" ")
    for l in range (i-1):
        print ("*", end=" ")
    print()

