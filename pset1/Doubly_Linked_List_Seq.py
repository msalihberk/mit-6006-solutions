class Doubly_Linked_List_Node:
    def __init__(self, x):
        self.item = x
        self.prev = None
        self.next = None

    def later_node(self, i):
        
        if i == 0: return self
        assert self.next
        return self.next.later_node(i - 1)

class Doubly_Linked_List_Seq:
    def __init__(self):
        self.head = None
        self.tail = None

    def __iter__(self):
        node = self.head
        while node:
            yield node.item
            node = node.next

    def __str__(self):
        return '-'.join([('(%s)' % x) for x in self])

    def build(self, X):
        for a in X:
            self.insert_last(a)

    def get_at(self, i):
        node = self.head.later_node(i)
        return node.item

    def set_at(self, i, x):
        node = self.head.later_node(i)
        node.item = x

    def insert_first(self, x):
        x = Doubly_Linked_List_Node(x)
        if self.head == None and self.tail == None:
            self.head = x
            self.tail = x
            x.prev = None
            x.next = None
            return

        self.head.prev = x
        x.next = self.head
        x.prev = None
        self.head = x

    def insert_last(self, x):
        x = Doubly_Linked_List_Node(x)
        if self.head == None and self.tail == None:
            self.head = x
            self.tail = x
            x.prev = None
            x.next = None
            return

        self.tail.next = x
        x.prev = self.tail
        x.next = None
        self.tail = x

    def delete_first(self):
        x = self.head
        if self.head == None or self.tail == None:
            return None
        elif self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None
        
        return x.item

    def delete_last(self):
        x = self.tail
        if self.head == None or self.tail == None:
            return None
        elif self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None
        
        return x.item

    def remove(self, x1, x2):
        L2 = Doubly_Linked_List_Seq()
        if x1.prev != None and x2.next != None:
            x1.prev.next = x2.next
            x2.next.prev = x1.prev
        elif x1.prev != None and x2.next == None:
            x1.prev.next = None
            self.tail = x1.prev
        elif x1.prev == None and x2.next != None:
            x2.next.prev = None
            self.head = x2.next
        else:
            self.head = None
            self.tail = None
        x1.prev = None
        x2.next = None
        L2.head = x1
        L2.tail = x2
        return L2

    def splice(self, x, L2):
        if L2.head == None or L2.tail == None:
            return
        if x == self.tail:
            x.next = L2.head
            L2.head.prev = x
            self.tail = L2.tail
            L2.tail.next = None
        else:
            L2.tail.next = x.next
            x.next.prev = L2.tail
            x.next = L2.head
            L2.head.prev = x

        L2.tail = None
        L2.head = None
