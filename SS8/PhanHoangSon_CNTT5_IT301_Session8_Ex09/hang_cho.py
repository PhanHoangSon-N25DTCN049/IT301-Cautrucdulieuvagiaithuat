"""Hàng chờ phát nhạc: danh sách liên kết đơn, mỗi node giữ một chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PlayQueue:
    def __init__(self):
        self.head = None    # bài sẽ phát tiếp theo
        self.tail = None    # bài cuối hàng chờ
        self.size = 0       # số bài đang chờ

    def add_song(self, code, title):
        """Thêm một bài vào cuối hàng chờ. Trả về thông báo (xem đề, mục 2.1)."""
        norm_code = code.strip().upper()
        norm_title = title.strip()
        current = self.head
        while current is not None:
            if current.value.split(" - ", 1)[0] == norm_code:
                return f"Bài {norm_code} đã có trong hàng chờ."
            current = current.next

        song_text = f"{norm_code} - {norm_title}"
        new_node = Node(song_text)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            # Nối trực tiếp vào sau tail để thêm cuối trong O(1)
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
        return f"Đã thêm: {song_text}"

    def play_next(self):
        """Lấy bài ở đầu hàng chờ ra để phát. Trả về thông báo (xem đề, mục 2.2)."""
        if self.head is None:
            return "Hàng chờ đang trống, không có bài để phát."
        song_text = self.head.value
        # Dời head sang node kế tiếp trong O(1)
        self.head = self.head.next
        if self.head is None:
            # Hàng chờ vừa phát hết bài cuối cùng -> đặt tail về None
            self.tail = None
        self.size -= 1
        return f"Đang phát: {song_text}"

    def remove_song(self, code):
        """Bỏ bài có mã code khỏi hàng chờ. Trả về thông báo (xem đề, mục 2.3)."""
        norm_code = code.strip().upper()
        prev_node = None
        current = self.head
        while current is not None:
            if current.value.split(" - ", 1)[0] == norm_code:
                if prev_node is None:
                    # Gỡ node đầu: dời head sang node kế tiếp
                    self.head = current.next
                else:
                    # Gỡ node giữa/cuối: nối node trước trực tiếp tới node sau current
                    prev_node.next = current.next
                if current is self.tail:
                    # Nếu gỡ node cuối, lùi tail về prev_node (sẽ là None nếu list chỉ có 1 bài)
                    self.tail = prev_node
                self.size -= 1
                return f"Đã bỏ: {current.value}"
            prev_node = current
            current = current.next
        return f"Không tìm thấy bài {norm_code} trong hàng chờ."

    def to_lines(self):
        """Trả về list các dòng hiển thị hàng chờ (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Hàng chờ đang trống."]
        lines = []
        current = self.head
        index = 1
        while current is not None:
            lines.append(f"{index}. {current.value}")
            current = current.next
            index += 1
        return lines


if __name__ == "__main__":
    queue = PlayQueue()
    print(queue.add_song("ZM001", "Bình minh trên phố"))
    print(queue.add_song("  zm002 ", " Mưa đêm "))
    print(queue.add_song("ZM003", "Đường về nhà"))
    print(queue.add_song("zm001", "Bình minh trên phố"))
    print(queue.remove_song("ZM999"))
    print(queue.remove_song("zm003"))
    print(queue.add_song("ZM004", "Phố cũ"))
    for line in queue.to_lines():
        print(line)
    print("Số bài đang chờ:", queue.size)
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    for line in queue.to_lines():
        print(line)
