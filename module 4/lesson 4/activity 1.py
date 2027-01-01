from array import array

temperatures = array("d", [28.5, 30.2, 31.8, 29.7, 27.9])
print("Temperatures:", temperatures)
print("First reading:", temperatures[0])
print("Last reading:", temperatures[-1])
print("Readings:", len(temperatures))

temperatures[1] = 30.8        
temperatures.append(32.1)       
temperatures.insert(2, 99.9)   
temperatures.remove(99.9)        
print("Updated:", temperatures)

print("First three:", temperatures[:3])
print("\nAll readings:")
for day, temp in enumerate(temperatures, start=1):
    print("Day", day, ":", temp, "°C")