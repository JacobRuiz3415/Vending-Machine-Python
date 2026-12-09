#Main Program
from item import item
from Stack import Stack

historyStack = Stack()
itemList = []

#searching and select
def selectItem(item):
    for i in itemList:
        if i == item:
            return i

    return -1


def displayItems():
    for i in itemList:
        print(f"{i.getName()}************ {i.getPrice()}")

def displayOptions():
    pass

# need to fix item if sold out
# need to make the method for the list
def buyingItem(product):
    product.sold(1)
    historyStack.push(f'{product.getName()} was sold for {product.getPrice()}')

def buyStock(product, n):
    product.restock(n)
    historyStack.push(f'{product.getName()} was restock by {n}')

def readItemListFile():
    print("readfile...")
    f = open("itemList", "r")
    lines = f.readlines()
    f.close()
    print(lines)

    for x in lines:
        line = x.split(",")
        itemList.append(item(line[0],line[1],line[2]))

    print("Done")

def outputHistory(stack):
    f = open("history", "w")
    #f.write(I1.show())
    while stack:
        f.write(historyStack.pop() + "\n")


def displayHistory():
    pass

print("Hello User")
print("for testing")
#testing item and mediod
I1 = item("soda", 3.44, 4)
print(I1.show())
# I1.sold()
buyingItem(I1)
print(I1.show())
print(historyStack.pop())


# second item(I2)
I2 = item("soda", 3.44, 4)

# testing output to a file
f = open("history", "w")
f.write(I1.show() + "\n")
f.write(historyStack.pop() + "\n")

#read the history file
f = open("history")
print(f.read())

#testing list wide