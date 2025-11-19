def add(a,b=[]):
    b.append(a)
    return b

print(add(1))  # Output: [1]
print(add(2))  # Output: [1, 2]

# The above code demonstrates the behavior of mutable default arguments in Python.
# Each time the function is called without a second argument,
# the same list 'b' is used, leading to accumulation of values.