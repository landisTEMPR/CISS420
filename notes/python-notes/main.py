##### GENERAL KNOWLEDGE #####
print(1)
print(1, 1 + 2, 3 + 7)
print(1, 1 + 2, 3 + 7, end = "") # removes the endline
print(1, 1 + 2, 3 + 7, end = "\n") # adds an endline
print(1, 2, 3, 4, flush = "true") # the equivalent to std::endl;
print("hello" + " " + "world")
print("hello" [1 + 2]) # prints the character at index 1 + 2 in the array
print("abc %s def %s!"  % (42, "hello"))
# substitues the values inside parenthesis after the mod operator 
# for the %s
x = 42 # initializes x as an int
print(x, type(x)) # prints the type of the variable x
x = 3.14 # initializes x as a float
print(x, type(x)) 
x = "hello" # initializes x as a string
print(x, type(x))

##### LOOPS #####
for i in [1, 3, 7]: # the [] is an array. Also known as a list in python
    print(i, i * i)
print([1, 3, 7]) # prints the list

xs = range(10) # sets xs as an interator pointer. It points to 0 - 9 in heap. creates vector in the heap
print(xs)
for i in xs:
    print(i)
ys = list(xs) # runs iterator pointer and captures values, then puts them in a list
print(ys)
for i in range(3, 10):
    print(i) # prints 3 up to 9
for i in range(3, 10, 2): # the two sets the increment amount for each pass of for loop
    print(i)

## making HTML table string
s = "<table border='1'>"
for i in range(5):
    s += "<tr><td>%s</td><td>%s</td></td>" % (i, i * i)

s += "</table>"
print(s)








