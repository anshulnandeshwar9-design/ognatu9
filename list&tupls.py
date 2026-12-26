marks = ["virat", 92, 78, "ab de villiers", 88]
print(marks)
print(len(marks))
print(marks[3])
print(marks[0])
print(marks[0:4])
print(marks[1:])
print(marks[:5])
marks.append("dhoni")
marks. reverse
print(marks)
# tuples
tup = (7,8,7,4,2,1,8,5)
print(type(tup))
print(tup.index(7))
print(tup.count(8))

#practice
#q1
baap = []
player1 = input("enter first player:")
player2 = input("enter second player:")
player3 = input("enter third player:")
baap.append(player1)
baap.append(player2)
baap.append(player3)
print(baap)

#q2
list1 = [1,2,3,4,3,2,1]
list2 = [1,2,3,4,5]
copy_list1 = list1.copy()
copy_list1.reverse()
if copy_list1 == list1:
    print("The list is a palindrome.")
else:
    print("The list is not a palindrome.")

 #dictionary in phython
info= {
"name": "yung",
"age": 21,
"marks":[60,78,43,67],
 }

print(info["age"])
student = {
    "name": "shristi",
    "subject": {
        "maths": 90,
        "science": 80,
        "english": 70

    }
}
print(student["name"])