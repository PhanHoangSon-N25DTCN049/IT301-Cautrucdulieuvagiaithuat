"""Bảng xếp hạng shop theo điểm đánh giá trên Lazada."""


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def is_valid_code(code):
    """Có sẵn. Mã shop hợp lệ: SL và đúng 3 chữ số, ví dụ SL101."""
    return len(code) == 5 and code[:2] == "SL" and code[2:].isdigit()


class SellerRanking:
    def __init__(self):
        # _board lưu (mã, điểm) luôn ở trạng thái đã xếp; _ratings lưu mã -> điểm để tra O(1)
        self._board = []
        self._ratings = {}

    @staticmethod
    def _comes_before(a, b):
        """True nếu cặp a đứng trước cặp b: điểm cao hơn, bằng điểm thì mã nhỏ hơn."""
        return a[1] > b[1] or (a[1] == b[1] and a[0] < b[0])

    @staticmethod
    def _is_valid_rating(rating):
        return not isinstance(rating, bool) and isinstance(rating, (int, float)) and 0 <= rating <= 5

    def _insert_sorted(self, item):
        """Chèn item vào đúng vị trí trong _board (một lượt Insertion sort, không dùng insert/sort)."""
        self._board.append(item)
        i = len(self._board) - 1
        while i > 0 and self._comes_before(item, self._board[i - 1]):
            self._board[i] = self._board[i - 1]
            i -= 1
        self._board[i] = item

    def add(self, code, rating):
        """Thêm shop mới với điểm rating (0 đến 5); trả về thông báo."""
        norm_code = normalize(code)
        if not is_valid_code(norm_code):
            return f"Mã không hợp lệ: {norm_code}"
        if not self._is_valid_rating(rating):
            return f"Điểm không hợp lệ: {rating}"
        if norm_code in self._ratings:
            return f"Shop đã có: {norm_code}"

        self._ratings[norm_code] = rating
        self._insert_sorted((norm_code, rating))
        return f"Đã thêm {norm_code}: {rating} sao"

    def update(self, code, rating):
        """Đổi điểm của shop đã có, giữ bảng đúng thứ tự; trả về thông báo."""
        if not self._is_valid_rating(rating):
            return f"Điểm không hợp lệ: {rating}"
        norm_code = normalize(code)
        if norm_code not in self._ratings:
            return f"Không có shop {norm_code}"

        old_rating = self._ratings[norm_code]
        for idx, (c, _) in enumerate(self._board):
            if c == norm_code:
                self._board.pop(idx)
                break

        self._ratings[norm_code] = rating
        self._insert_sorted((norm_code, rating))
        return f"Đã cập nhật {norm_code}: {old_rating} -> {rating} sao"

    def top(self, k):
        """List k dòng đầu bảng dạng "1. SL103 4.9 sao"; k <= 0 trả về []."""
        if k <= 0:
            return []
        return [f"{i + 1}. {c} {r} sao" for i, (c, r) in enumerate(self._board[:k])]

    def rank_of(self, code):
        """Thông báo hạng của shop dạng "SL103 đứng thứ 2/4"."""
        norm_code = normalize(code)
        if norm_code not in self._ratings:
            return f"Không có shop {norm_code}"
        for idx, (c, _) in enumerate(self._board):
            if c == norm_code:
                return f"{norm_code} đứng thứ {idx + 1}/{len(self._board)}"
        return f"Không có shop {norm_code}"


if __name__ == "__main__":
    ranking = SellerRanking()
    for code, rating in (("SL101", 4.6), ("SL102", 4.9), (" sl103 ", 4.6), ("SL1A4", 4.0),
                         ("SL104", 5.3), ("SL101", 3.0), ("SL105", 3.8)):
        print(ranking.add(code, rating))
    print("\n".join(ranking.top(3)))
    print(ranking.update("SL105", 4.95))
    print(ranking.update("SL999", 4.0))
    print(ranking.rank_of("sl103"), "|", ranking.rank_of("SL105"))
    print(ranking.top(0), len(ranking.top(10)))
