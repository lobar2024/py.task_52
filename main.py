class Node:
    def __init__(self, val):
        self.val  = val
        self.prev = self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = self.tail = None
        self._size = 0

    def append(self, val):
        node = Node(val)
        if not self.tail:
            self.head = self.tail = node
        else:
            node.prev      = self.tail
            self.tail.next = node
            self.tail      = node
        self._size += 1

    def prepend(self, val):
        node = Node(val)
        if not self.head:
            self.head = self.tail = node
        else:
            node.next       = self.head
            self.head.prev  = node
            self.head       = node
        self._size += 1

    def delete(self, val):
        cur = self.head
        while cur:
            if cur.val == val:
                if cur.prev: cur.prev.next = cur.next
                else:        self.head     = cur.next
                if cur.next: cur.next.prev = cur.prev
                else:        self.tail     = cur.prev
                self._size -= 1
                return
            cur = cur.next

    def forward(self):
        result, cur = [], self.head
        while cur: result.append(cur.val); cur = cur.next
        return result

    def backward(self):
        result, cur = [], self.tail
        while cur: result.append(cur.val); cur = cur.prev
        return result

    def __len__(self):  return self._size
    def __str__(self):  return " <-> ".join(map(str, self.forward()))

if __name__ == "__main__":
    dll = DoublyLinkedList()
    for v in [1,2,3,4,5]: dll.append(v)
    print("Oldinga :", dll.forward())
    print("Orqaga  :", dll.backward())
    dll.delete(3)
    dll.prepend(0)
    print("O'zgargan:", dll)
