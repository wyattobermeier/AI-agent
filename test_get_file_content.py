from functions.get_file_content import get_file_content
print("Testing lorem.txt")
test1 = get_file_content("calculator", "lorem.txt")
if len(test1) > 10000 and '[...File "lorem.txt" truncated at 10000 characters]' in test1:
	print("Test 1 Passed")
print(test1)
print("--------------------------------------------")
print("Testing main.py")
test2 = get_file_content("calculator", "main.py")
if "Error: Cannot read" not in test2 and "Error: File not found" not in test2:
	print("Test 2 Passed")
print(test2)
print("--------------------------------------------")
print("Testing pkg/calculator.py")
test3 = get_file_content("calculator", "pkg/calculator.py")
if "Error: Cannot read" not in test3 and "Error: File not found" not in test3:
	print("Test 3 Passed")
print(test3)
print("--------------------------------------------")
print("Testing /bin/cat")
test4 = get_file_content("calculator", "/bin/cat")
if "Error: Cannot read" in test4 and "Error: File not found" not in test4:
	print("Test 4 Passed")
print(test4)
print("--------------------------------------------")
print("Testing pkg/does_not_exist.py")
test5 = get_file_content("calculator", "pkg/does_not_exist")
if "Error: Cannot read" not in test5 and "Error: File not found" in test5:
	print("Test 5 Passed")
print(test5)
print("--------------------------------------------")
