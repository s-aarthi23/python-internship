class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

    def delete_beginning(self):
        if self.head is None:
            print("List is empty")
        else:
            self.head = self.head.next

    def delete_end(self):
        if self.head is None:
            print("List is empty")
        elif self.head.next is None:
            self.head = None
        else:
            temp = self.head
            while temp.next.next:
                temp = temp.next
            temp.next = None

    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


l = LinkedList()

l.insert(10)
l.insert(20)
l.insert(30)
l.insert(40)

print("Before deletion:")
l.display()

l.delete_beginning()

print("After deletion:")
l.display()