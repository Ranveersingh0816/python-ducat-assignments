#1. Create a string "Python Programming" and print only "Programming" using slicing.
string="python programing"
print(string[7::])

#2. From "Hello World", print "World" using negative indexing.
string1="hello world"
print(string1[-5::1])

#3. Given text = "Developer", print every second character using slicing.
string2="developer"
print(string2[1:len(string2)-1:2])

#4. Reverse the string "OpenAI" using slicing.
string3="openAI"
print(string3[::-1])

#5. Extract "gram" from "Programming" using slicing.
string4="progarming"
print(string4[3:7:1])

#6. Given text = "Data Science", replace "Science" with "Analysis".
string6="data science"
result=string6.replace("science","analysis")
print(result)

#7. Convert "python is fun" into uppercase and store it in a new variable.
string7="python is fun"
result=string7.upper()
print(result)

# 8. Convert "WELCOME" into lowercase and print it.
string8="WELCOME"
result=string8.lower()
print(result)

# 9. Count how many times "e" appears in "experience".
string9="experience"
result=string9.count("e")
print(result)

# 10. Find the index of "a" in "banana" (first occurrence).
string10="banana"
result=(string10.index("a"))
print(result)

# 11. Remove leading and trailing spaces from " Hello Python ".
string11=" hello python "
result=string11.strip()
print(result)

# 12. Replace all spaces in "I love coding" with _.
string12="I love coding"
result=string12.replace(" ","")
print(result)

# 13. From "ABCDEFGHIJ", extract "CDEFG" using slicing.
string13="ABCDEFGHIJ"
result=(string13[2:7:1])
print(result)

# 14. Print the last 4 characters of "JavaScript".
string14="Javascript"
result=(string14[-4::])
print(result)

# 15. From "FullStack", print characters from index 1 to second last.
string15="FullStack"
result=string15[1:-1:1]
print(result)

# 16. Create variables: name = "Aman", age = 25. Use f-string to print "My name is Aman and I am 25
# years old".
name="aman"
age=25
print(f" my name is {name} i am {age}")

# 17. Create variables: apples = 3, bananas = 2. Use .format() to print "I have 3 apples and 2
# bananas".
apple=3
bananas=2
string="I have {} apples and {} bananas"
result=string.format(apple,bananas)
print(result)

# 18. Print the string: This is "Python" using escape characters.
string='this is "python"'

# 19. Create a multi-line string for an address using triple quotes.
string=''' my name is 
ranveer 
singh
rathore
'''
print(string)

# 20. Print a string with a new line using \n.
string="i am from \n i am from kota \n rajasthan"
print(string)

# 21. Convert "hello world" into "Hello World" using string methods.
string="hello world"
result=string.title()
print(result)

# 22. Swap the case of "PyThOn".
string="PyThOn"
result=string.swapcase()
print(result)

# 23. Find the length of "Artificial Intelligence".
string="artificial intelligence"
result=len(string)
print(result)

# 24. From "MachineLearning", extract "Learning" using slicing.
string="machinelearning"
result=(string[7:len(string)])
print(result)

# 25. Print characters from index 2 to 8 in "DataAnalytics".
string="DataAnalytics"
result=string[2:8]
print(result)

# 26. Replace "2024" with "2025" in "Happy New Year 2024".
string="Happy New Year 2024"
result=string.replace("2024","2025")
print(result)

# 27. Find the position of "@" in "user@gmail.com".
string="user@gmail.com"
result=string.find("@")
print(result)


# 28. Convert "123" (string) into integer.
string="123"
number=int(string)
print(string)
print(type(number))


# 29. Convert integer 456 into string and concatenate with "Number: ".
interger=456
string="456"
result=(str(interger)+string)
print(result)

# 30. Remove all occurrences of "a" from "banana" using string methods.
string="banana"
result=string.replace("a","")
print(result)