gen = (x for x in range(10))

for i in gen:
    print(i)

print("second usage start...")
for i in gen:
    print(i)
    
print("end")