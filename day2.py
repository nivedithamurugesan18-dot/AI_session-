<<<<<<< HEAD
college="jjcet"
year=3
print(college,year)
print()
print("qn2")
attendence=int(input())
if attendence>=75:
    print("You can write the exam")
else:
    print("Attendance is low")
print()
print("qn3")
arr=["library","exam","bus pass"]
for i in arr:
    print(i,end=" ")
print()
print("qn4")
while True:
    value = input("Enter your query: ").lower()

    if value == "bye":
        print("Bot: Thank you!")
        break

    elif value == "library":
        print("Bot: The library is open from 8:30 AM to 6:00 PM, Monday to Saturday")

    elif value == "bus":
        print("Bot: Apply for a bus pass at the transport office")

    else:
=======
college="jjcet"
year=3
print(college,year)
print()
print("qn2")
attendence=int(input())
if attendence>=75:
    print("You can write the exam")
else:
    print("Attendance is low")
print()
print("qn3")
arr=["library","exam","bus pass"]
for i in arr:
    print(i,end=" ")
print()
print("qn4")
while True:
    value = input("Enter your query: ").lower()

    if value == "bye":
        print("Bot: Thank you!")
        break

    elif value == "library":
        print("Bot: The library is open from 8:30 AM to 6:00 PM, Monday to Saturday")

    elif value == "bus":
        print("Bot: Apply for a bus pass at the transport office")

    else:
>>>>>>> 9d7b83877a4ffb4911c3baef47665c6ff850c330
        print("Bot: I do not know. Please contact the office")