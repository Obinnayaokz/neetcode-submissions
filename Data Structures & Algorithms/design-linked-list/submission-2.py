class ListNode:

    def __init__(self, val, prev = None, next = None):
        self.val = val
        self.prev = prev
        self.next = next

class MyLinkedList:

    def __init__(self):
        self.head = ListNode(0)
        self.tail = ListNode(0)
        self.head.next = self.tail
        self.tail.prev = self.head    

    def get(self, index: int) -> int:
        if index < 0:
            return -1
        cur = self.head.next
        while cur is not self.tail:
            if index == 0:
                return cur.val
            index -= 1
            cur = cur.next 
        return -1

    def addAtHead(self, val: int) -> None:
        node = ListNode(val)
        prev = self.head
        next = self.head.next
        prev.next = node
        node.next = next
        next.prev = node
        node.prev = prev
 

    def addAtTail(self, val: int) -> None:
        node = ListNode(val)
        prev = self.tail.prev
        next = self.tail
        prev.next = node
        node.next = next
        next.prev = node
        node.prev = prev
        

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0:
            return
        cur = self.head.next
        while cur is not self.tail and index > 0:
            cur = cur.next
            index -=1
        if index == 0:
            node = ListNode(val)
            prev = cur.prev
            next = cur
            prev.next = node
            node.next = next
            next.prev = node
            node.prev = prev    
           
       

    def deleteAtIndex(self, index: int) -> None:
        if index < 0:
            return
        cur = self.head.next
        while cur is not self.tail and index > 0:
            cur = cur.next
            index -= 1
        if index == 0 and cur is not self.tail:
            prev = cur.prev
            next = cur.next
            prev.next = next
            next.prev = prev
            
        

                
        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)