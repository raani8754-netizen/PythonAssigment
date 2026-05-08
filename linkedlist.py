class Node:
    def __init__(self, data):
        self.data = data
        self.next = None



node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

node1.next = node2
node2.next = node3


current = node1

while current is not None:
    print(current.data)
    current = current.next


class LinkedList:
    def __init__(self):
        self.head = None


    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node


    def display(self):
        current = self.head

        while current is not None:
            print(current.data)
            current = current.next

    def search(self, data):
        current = self.head

        while current is not None:
            if current.data == data:
                return "Value found"

            current = current.next

        return "Value not found"



ll = LinkedList()

# Add values
ll.append(20)
ll.append(30)
ll.append(40)


print("Linked List:")
ll.display()


print(ll.search(20))
print(ll.search(50))