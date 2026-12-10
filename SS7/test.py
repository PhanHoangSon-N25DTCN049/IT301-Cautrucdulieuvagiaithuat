class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None                     # mới ở bài này: nút cuối

    def to_text(self):                       # như Lesson 02
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def add_first(self, value):
        node = Node(value, self.head)        # (1) nút mới trỏ vào nút đầu cũ
        self.head = node                     # (2) head chuyển sang nút mới
        if self.tail is None:                # hàng đang rỗng
            self.tail = node

    def add_last(self, value):
        node = Node(value)
        if self.head is None:                # rỗng: nút mới vừa là head vừa là tail
            self.head = node
            self.tail = node
        else:
            self.tail.next = node            # (1) next của nút cuối cũ trỏ vào nút mới
            self.tail = node                 # (2) tail chuyển sang nút mới

    def remove_fist(self):
        if self.head is None:
            raise IndexError("Không có giá trị")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return value

    def remove(self, value):
        if self.head is None:
            return False
        if self.head.value == value:
            self.remove_fist()
            return True
        prev = self.head
        while prev.next is not None:
            if prev.next.value == value:
                if prev.next is self.tail:
                    self.tail = prev
                prev.next = prev.next.next
                return True
            prev = prev.next
        return False