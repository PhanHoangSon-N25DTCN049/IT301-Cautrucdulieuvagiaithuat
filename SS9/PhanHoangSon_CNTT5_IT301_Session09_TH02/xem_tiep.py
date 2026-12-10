"""Nghiệp vụ danh sách "Xem tiếp" của ứng dụng FPT Play.

Danh sách là danh sách liên kết đơn có head (chương trình xem gần nhất) và tail (chương trình lâu nhất chưa xem lại).
Giữ tối đa MAX_SHOWS chương trình. Không dùng list Python để lưu danh sách.
"""

MAX_SHOWS = 5


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ContinueList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def add_first(self, value):
        """Thêm value vào đầu (trước head); danh sách rỗng thì node mới cũng là tail."""
        new_node = Node(value, self.head)
        self.head = new_node
        if self.tail is None:
            self.tail = new_node

    def add_last(self, value):
        """Thêm value vào cuối (sau tail)."""
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def count(self):
        """Số node, đếm bằng cách duyệt từ head."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def find(self, value):
        """Vị trí (đếm từ 0) của node đầu tiên có giá trị value, không có trả None."""
        index = 0
        current = self.head
        while current is not None:
            if current.value == value:
                return index
            index += 1
            current = current.next
        return None

    def remove(self, value):
        """Xóa node đầu tiên có giá trị value, trả True; không có trả False. Giữ đúng head, tail ở mọi trường hợp."""
        previous = None
        current = self.head
        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                if current is self.tail:
                    self.tail = previous
                return True
            previous = current
            current = current.next
        return False


def make_list():
    """Có sẵn. Danh sách mẫu, chương trình xem gần nhất đứng đầu."""
    shows = ContinueList()
    for title in ["Cà phê sáng", "V-League vòng 5", "Thời sự 19h", "Phim tối thứ Bảy"]:
        shows.add_last(title)
    return shows


def check_title(text):
    """Tên bỏ khoảng trắng hai đầu; rỗng hoặc dài hơn 40 ký tự báo ValueError("Tên chương trình phải có từ 1 đến 40 ký tự")."""
    title = text.strip()
    if len(title) < 1 or len(title) > 40:
        raise ValueError("Tên chương trình phải có từ 1 đến 40 ký tự")
    return title


def watch(shows, text):
    """Người dùng mở chương trình text: đưa lên đầu (đã có thì chuyển lên, không lặp). Vượt MAX_SHOWS thì bỏ chương trình ở tail.
    Trả về tên chương trình bị bỏ, hoặc None."""
    title = check_title(text)
    shows.remove(title)
    shows.add_first(title)
    if shows.count() > MAX_SHOWS:
        oldest_title = shows.tail.value
        shows.remove(oldest_title)
        return oldest_title
    return None


def finish(shows, text):
    """Xem xong: xóa chương trình text, trả về tên; không có báo ValueError("Không có <tên> trong danh sách xem tiếp")."""
    title = check_title(text)
    if not shows.remove(title):
        raise ValueError(f"Không có {title} trong danh sách xem tiếp")
    return title


def next_show(shows):
    """Chương trình ở head, danh sách rỗng trả None."""
    if shows.head is None:
        return None
    return shows.head.value
