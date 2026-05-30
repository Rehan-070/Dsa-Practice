class Node:
    def __init__(self,x):
        self.data=x
        self.next=None

#Singly LL insertion Oprations of 3 sides
head=Node(10)
while True:
    print("\n1 . Beg \n2 . In Between \n3 . Last\n4 . Display")
    ch=int(input("Enter the choise : "))
    if ch==1:
        e=int(input("Enter the num-b : "))
        n=Node(e)
        n.next=head
        head=n

        s=head
        while s:
            print(s.data,end="->")
            s=s.next
    elif ch==2:
        i=int(input("Enter the position : "))
        e=int(input("Enter the num-m : "))
        n=Node(e)
        temp=head
        for _ in range(i):
            temp=temp.next
        # if temp.next==None:print("Limit reach")
        n.next=temp.next
        temp.next=n

        s=head
        while s:
            print(s.data,end="->")
            s=s.next
    elif ch==3:
        e=int(input("Enter the num-l : "))
        n=Node(e)
        temp=head
        while temp.next!=None:
            temp=temp.next
        temp.next=n
        

        s=head
        while s:
            print(s.data,end="->")
            s=s.next
    elif ch==4:
       
        s=head
        while s:
            print(s.data,end="->")
            s=s.next

        


        
            