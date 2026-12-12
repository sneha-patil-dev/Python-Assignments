a = 10
b = 10
print(id(a))
print(id(b))

# The first block prints the same memory address twice: 140725456922008,140725456922008.


a = [10]
b = [10]
print(id(a))
print(id(b))
 
#The second block prints different memory addresses: 2076341417472,2076341301504