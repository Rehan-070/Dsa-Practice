stack=[1,2,3]
def Push(x):
    if len(stack) == []:
        print("Stack is Empty")
    return stack[:len(stack)]+[x]+stack[len(stack):]
    
    
    
x=int(input("Enter the number to push :"))
print(Push(x))




