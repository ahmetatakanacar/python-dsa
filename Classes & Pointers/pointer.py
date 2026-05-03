num1 = 11
num2 = num1

print("before num2 value is updated:")
print("num1 =", num1)
print("num2 =", num2)

print("num1 points to:", id(num1))
print("num2 points to:", id(num2))

num2 = 22

print("after num2 value is updated:")
print("num1 =", num1)
print("num2 =", num2)

print("num1 points to:", id(num1))
print("num2 points to:", id(num2))

print("-"*50)

dict1 = {
      "value": 11
}
dict2 = dict1

print("before value is updated")
print("dict1 =", dict1)
print("dict2 =", dict2)

print("\ndict1 points to:", id(dict1))
print("dict2 points to:", id(dict2))

dict2["value"] = 33

print("" \
"\nafter value is updated")
print("dict1 = ", dict1)
print("dict2 = ", dict2)

print("\ndict1 points to:", id(dict1))
print("dict2 points to:", id(dict2))