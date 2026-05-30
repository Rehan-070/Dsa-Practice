class Node:
    def __init__(self,val=0):
        self.val=val
        self.left=None
        self.right=None

class BinaryTree:
    
    def insert(self,root,val):
        n=Node(val)
        if root is None:return n

        q=[root]
        while len(q)>0:
            t=q.pop(0)

            if t.left is None:
                t.left=n
                return root
            else :
                q.append(t.left)

            if t.right is None:
                t.right=n
                return root
            else:
                q.append(t.right)
        return root

            

root=None

root=BinaryTree.insert(root,10)
root=BinaryTree.insert(root,20)
root=BinaryTree.insert(root,30)

print(root.val,root.left,root.right)

