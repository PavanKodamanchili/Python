name = "rocky"
age = 21
price = 25.25
valid = True
print(age)
print(type(name))
print(type(valid))


price = 1250
discount = 0.10
tax = 0.05
final = price*(1-discount) + (price*(1-discount))*tax
print(final)

#Datatypes --->numeric,boolean,None,Sequences(collections)[strings,Lists,Sets,Dictionaries(mapping)]

#python by default allows type (implicit)
#numeric ---> int,float,complex

age = 21
print(type(age))


#float -->

discount =0.10
print(type(discount))

#complex --->
data = 2+ 3j
print(type(data))


#boolean--> True/False

#typecasting---> converting a type of data into another data type
#every built-in datatypes is a built-in funtion.

age = 21

b = float(age)

print(b)

d=complex(age)
print(d)
