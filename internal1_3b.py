students=["asha","rahul","meena","kiran"]
for name in students:
    print(name)
print("\n")
if "rahul" in students:
    print("rahul is present in the list.")

if"gautam" not in students:
    print("gautam is not in the list.")

print("\n")
s1,s2,s3,s4 = students
print(s1)
print(s2)

print("\n")
for index, name in enumerate(students):
    print(f"position{index}:{name}")
