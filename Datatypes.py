Python 3.11.1 (tags/v3.11.1:a7a450f, Dec  6 2022, 19:58:39) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#datatypes
a=10
type(a)
<class 'int'>
b=2.5
type(b)
<class 'float'>
c='python'
type(c)
<class 'str'>
d="code"
type(d)
<class 'str'>
e='''codegnan'''
type(e)
<class 'str'>
f=7+9j
type(f)
<class 'complex'>
x=6j+3
type(x)
<class 'complex'>
y=7j
type(y)
<class 'complex'>
a=9i+4
SyntaxError: invalid decimal literal
# error rises if we use i
a=9j+4
type(a)
<class 'complex'>
b=True
type(b)
<class 'bool'>
c=False
type(c)
<class 'bool'>
d="True"
type(d)
<class 'str'>
# if we use quotes for bool values it considered as string.
d=True
type(d)
<class 'bool'>
e=true
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    e=true
NameError: name 'true' is not defined. Did you mean: 'True'?
# we should keep caps for first letter because they are keywords
e= True
type(e)
<class 'bool'>

#datatype conversions

#int
int(3)
3
int(4.5)
4
int("hi")
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    int("hi")
ValueError: invalid literal for int() with base 10: 'hi'
int(5+9j)
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    int(5+9j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0

#float
float(3)
3.0
float(4.4)
4.4
float("code")
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    float("code")
ValueError: could not convert string to float: 'code'
float(9+6j)
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    float(9+6j)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> float(True)
1.0
>>> float(False)
0.0
>>> 
>>> #string
>>> str(1)
'1'
>>> str(6.5)
'6.5'
>>> str("coding")
'coding'
>>> str(3+6j)
'(3+6j)'
>>> str('True')
'True'
>>> str('False')
'False'
>>> 
>>> #complex
>>> complex(2)
(2+0j)
>>> complex(7.4)
(7.4+0j)
>>> complex("pari")
Traceback (most recent call last):
  File "<pyshell#64>", line 1, in <module>
    complex("pari")
ValueError: complex() arg is a malformed string
>>> complex(5+8j)
(5+8j)
>>> complex(True)
(1+0j)
>>> complex(False)
0j
>>> 
>>> #boolean
>>> bool(2)
True
>>> bool(9.2)
True
>>> bool("python")
True
>>> bool(4+5j)
True
bool(True)
True
bool(False)
False
