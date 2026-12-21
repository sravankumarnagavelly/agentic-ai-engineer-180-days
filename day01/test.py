import re
text = input()
numbers = re.findall(
            r"-?\d+(?:\.\d+)?",
            text)
print(numbers)
a, b = map(float, numbers[:2])
print(a)

print(text)