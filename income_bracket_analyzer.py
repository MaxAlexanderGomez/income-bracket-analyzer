# MaxGomez

# Setting up counters for each income bracket
count1 = 0
count2 = 0
count3 = 0
count4 = 0

# First person
income1 = int(input("Please enter yearly income of first person :\n"))

if (income1 < 30000):
    count1 = count1 + 1

elif (income1 > 30000 and income1 <= 50000):
    count2 = count2 + 1

elif (income1 > 50000 and income1 <= 75000):
    count3 = count3 + 1

elif (income1 > 75000):
    count4 = count4 + 1


# Second person
income2 = int(input("Please enter yearly income of second person :\n"))

if (income2 < 30000):
    count1 = count1 + 1

elif (income2 > 30000 and income2 <= 50000):
    count2 = count2 + 1

elif (income2 > 50000 and income2 <= 75000):
    count3 = count3 + 1

elif (income2 > 75000):
    count4 = count4 + 1


# Third person
income3 = int(input("Please enter yearly income of third person :\n"))

if (income3 < 30000):
    count1 = count1 + 1

elif (income3 > 30000 and income3 <= 50000):
    count2 = count2 + 1

elif (income3 > 50000 and income3 <= 75000):
    count3 = count3 + 1

elif (income3 > 75000):
    count4 = count4 + 1


# Fourth person
income4 = int(input("Please enter yearly income of fourth person :\n"))

if (income4 < 30000):
    count1 = count1 + 1

elif (income4 > 30000 and income4 <= 50000):
    count2 = count2 + 1

elif (income4 > 50000 and income4 <= 75000):
    count3 = count3 + 1

elif (income4 > 75000):
    count4 = count4 + 1


# Fifth person
income5 = int(input("Please enter yearly income of fifth person :\n"))

if (income5 < 30000):
    count1 = count1 + 1

elif (income5 > 30000 and income5 <= 50000):
    count2 = count2 + 1

elif (income5 > 50000 and income5 <= 75000):
    count3 = count3 + 1

elif (income5 > 75000):
    count4 = count4 + 1


# Sixth person
income6 = int(input("Please enter yearly income of sixth person :\n"))

if (income6 < 30000):
    count1 = count1 + 1

elif (income6 > 30000 and income6 <= 50000):
    count2 = count2 + 1

elif (income6 > 50000 and income6 <= 75000):
    count3 = count3 + 1

elif (income6 > 75000):
    count4 = count4 + 1


# Seventh person
income7 = int(input("Please enter yearly income of seventh person :\n"))

if (income7 < 30000):
    count1 = count1 + 1

elif (income7 > 30000 and income7 <= 50000):
    count2 = count2 + 1

elif (income7 > 50000 and income7 <= 75000):
    count3 = count3 + 1

elif (income7 > 75000):
    count4 = count4 + 1


# Printing the results
print("Number of people who made less than or equal to 30000 is :" + str(count1))
print("Number of people who made above 30000 and less than or equal to 50000 is :" + str(count2))
print("Number of people who made above 50000 and less than or equal to 75000 is :" + str(count3))
print("Number of people who made above 75000 is :" + str(count4))

# Calculate total earnings
total = income1 + income2 + income3 + income4 + income5 + income6 + income7

print("The total(Combined) earning made by all people is :" + str(total))
