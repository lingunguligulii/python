from array import array 

products = ["Robots", "Puzzles", "Footballs", "Yo-yos"]
stock = array("i", [120, 35, 200, 18])

def show():
    print("\n===== STOCK =====")
for i in range(len(products)):
    print(products[i], ":" ,stock[i])
    if stock[i]<30:
        print("Low stock")

show()

name = input("\nWhich product arrived?")
if name in products:
    i = products.index(name)
    amount = int(input("How many boxes? "))
    stock[i] += amount 
    print("Restocked", name)
else:
    print("Unknown products.")

show()
print("\nTotal items:", sum(stock))
best = stock.index(max(stock))
print("Best stocked:", products[best])