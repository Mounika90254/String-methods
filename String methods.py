Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#String methods
#it defines length of the string i.e how many letters in string are denoted.
#len()
a="python"
len(a)
6
b="python course"
len(b)
13
c=""
len(c)
0
d=" "
len(d)
1

#count is not a built in function.It specifies how many words are repeated in the string.
a="Twinkle Twinkle little star"
a.count("Twinkle")
2
a.count("twinkle")
0
a.count("k")
2
a.count(" ")
3

#Escape sequences:
#\n->new line
#\t->tab space-(4 spaces)
a="name:\nmobile num:\tmail id:"

print(a)
name:
mobile num:	mail id:
b="name:mounika\nmobile num:1234567899\tmail id:penumudimounika2206@gmail.com"
print(b)
name:mounika
mobile num:1234567899	mail id:penumudimounika2206@gmail.com
mobile num:1234567899	mail id:penumudimounika2206@gmail.com
SyntaxError: invalid syntax


#Replace-swaps/interchange the words in the string.
a="Wait until you succeed"
a.replace("Wait","Work")
'Work until you succeed'

#find():Finds the position of the letter:
a="Code"
a.find("d")
2


#Upper()-gives all alphabets in the string in capitals
a="Python"
a.upper()
'PYTHON'

#lower()-gives all alphabets in the string in smalls
b="CODE"
b.lower()
'code'

#Capitalize()-First letter of the string will be in capitals
c="india"
c.capitalize()
'India'

d="artificial intelligence"
d.title()
'Artificial Intelligence'
e="i am in class"
e.capitalize()
'I am in class'
e[3].upper()
'M'
a="hello"
a.isupper()
False
a.islower()
True
a.isdigit()
False
a.isalpha()
True

#spaces arent considered as alphabets
b="Hello world"
b.isupper()
False
b.islower()
False
b.isalpha()
False
b.isdigit()
False

#alnum()is used to denote alphabets nd numericals.
d="123"
d.isdigit()
True

e="mounika123"
e.isalnum()
True

#Strip()-removes wide spaces in the string.
a="         mounika           "
a.strip()
'mounika'
a.lstrip()
'mounika           '
a.rightstrip()
Traceback (most recent call last):
  File "<pyshell#80>", line 1, in <module>
    a.rightstrip()
AttributeError: 'str' object has no attribute 'rightstrip'
a.rstrip()
'         mounika'

#split()-separates the string which is present in the group of strings.
a="Python c c++ java"
a.split()
['Python', 'c', 'c++', 'java']
b="mounika nidhi ujwala chandana bhanu"
b.split()
['mounika', 'nidhi', 'ujwala', 'chandana', 'bhanu']


#join()-merging the string is called join
#it should always start with inverted commas
a="python","c","java"
"".join(a)
'pythoncjava'
" ".join(a)
'python c java'
"m".join(a)
'pythonmcmjava'

#concatenation-merging of string is called concatenation.
a="artificial intelligence"
b="machine learning"
print(a+b)
artificial intelligencemachine learning
print(a+" "+b)
artificial intelligence machine learning
artificial intelligence machine learning
SyntaxError: invalid syntax


fname="mounika"
lname="penumudi"
print(fname+lname)
mounikapenumudi
print(fname+" "+lname)
mounika penumudi
'''print((fname.title()+lname.title())'''
'print((fname.title()+lname.title())'

print(fname.title()+" "+lname.title())
Mounika Penumudi
print((fname+" "+lname).title())
Mounika Penumudi


>>> #formating-used to store additional data in strings
>>> a="vja"
>>> print("the city is",a)
the city is vja
>>> b="python"
>>> print("The couse is",b)
The couse is python
>>> The couse is python
SyntaxError: invalid syntax
>>> 
>>> #format method():
>>> a="Sky"
>>> b="Salt"
>>> print("Hello {}{}".format(a,b))
Hello SkySalt
>>> print("Hello {} {}".format(a,b))
Hello Sky Salt
>>> print("Hello {} hello{}".format(a,b))
Hello Sky helloSalt
>>> print("Hello {} hello {}".format(a,b))
Hello Sky hello Salt
>>> 
>>> #fstring()
>>> a="Doraemon"
>>> b="Nobitha"
>>> print(f"Hello {a}{b}")
Hello DoraemonNobitha
>>> print(f"Hello {a} {b}")
Hello Doraemon Nobitha
>>> print(f"hello {s} hello {b}")
Traceback (most recent call last):
  File "<pyshell#137>", line 1, in <module>
    print(f"hello {s} hello {b}")
NameError: name 's' is not defined
>>> print(f"hello {a} hello {b}")
hello Doraemon hello Nobitha
>>> hello Doraemon hello Nobitha
SyntaxError: invalid syntax
>>> 
