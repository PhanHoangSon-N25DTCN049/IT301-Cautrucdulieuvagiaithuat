"""Phần 2 (AI-1): điều phối hai hàng chờ (ưu tiên, thường) của một trạm sạc."""
from collections import deque
from ctdl import LinkedQueue

NGUONG_UU_TIEN = 20             # pin dưới mức này (%) vào hàng ưu tiên
TOI_DA_UU_TIEN_LIEN_TIEP = 3    # sau 3 xe ưu tiên liên tiếp phải gọi 1 xe thường (nếu có)
SO_XE_GAN_DAY = 5


def chuan_hoa_bien_so(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, viết hoa. Hợp lệ khi có dạng 2 chữ số, 1 chữ cái, dấu -,
    3 chữ số, dấu ., 2 chữ số (ví dụ 51K-123.45). Sai báo ValueError("Biển số không hợp lệ")."""
    bs = text.strip().upper()
    ok = (len(bs) == 10 and bs[:2].isdigit() and bs[2].isalpha() and bs[2].isascii() and bs[3] == "-"
          and bs[4:7].isdigit() and bs[7] == "." and bs[8:].isdigit())
    if not ok:
        raise ValueError("Biển số không hợp lệ")
    return bs


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self._lien_tiep = 0                          # số xe ưu tiên vừa gọi liên tiếp
        self.gan_day = deque(maxlen=SO_XE_GAN_DAY)   # các xe vừa gọi, mới nhất ở cuối

    def xe_den(self, bien_so_text, pin_text):
        """Xếp xe vào hàng. Biển số chuẩn hoá bằng chuan_hoa_bien_so. Pin là số nguyên 0-100
        (sai báo ValueError("Pin phải là số nguyên từ 0 đến 100")). Xe đã có trong một trong hai hàng
        báo ValueError("Xe đã có trong hàng chờ"). Pin < NGUONG_UU_TIEN vào hàng ưu tiên.
        Trả về ("uu_tien" hoặc "thuong", biển số đã chuẩn hoá)."""
        bien_so = chuan_hoa_bien_so(bien_so_text)
        try:  
            pin = int(str(pin_text).strip())
        except ValueError:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        if not (0 <= pin <= 100):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")

        if bien_so in self.hang_uu_tien.to_list() or bien_so in self.hang_thuong.to_list():
            raise ValueError("Xe đã có trong hàng chờ")

        if pin < NGUONG_UU_TIEN:
            self.hang_uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)
        self.hang_thuong.enqueue(bien_so)
        return ("thuong", bien_so)

    def goi_xe(self):
        """Gọi xe tiếp theo vào trụ sạc, trả về biển số; hai hàng đều rỗng trả None.
        Hàng ưu tiên trước, trừ khi đã gọi TOI_DA_UU_TIEN_LIEN_TIEP xe ưu tiên liên tiếp và hàng thường có xe.
        Gọi một xe thường thì đếm liên tiếp về 0. Xe được gọi thêm vào gan_day."""
        if self.hang_uu_tien.is_empty() and self.hang_thuong.is_empty():
            return None

        if self.hang_uu_tien.is_empty():
            bien_so = self.hang_thuong.dequeue()
            self._lien_tiep = 0
        elif self._lien_tiep >= TOI_DA_UU_TIEN_LIEN_TIEP and not self.hang_thuong.is_empty():
            bien_so = self.hang_thuong.dequeue()
            self._lien_tiep = 0
        else:
            bien_so = self.hang_uu_tien.dequeue()
            self._lien_tiep += 1

        self.gan_day.append(bien_so)
        return bien_so

    def roi_hang(self, bien_so_text):
        """Xe rời hàng chờ (tìm ở hàng ưu tiên trước, rồi hàng thường). Trả True/False.
        Biển số sai định dạng báo ValueError("Biển số không hợp lệ")."""
        bien_so = chuan_hoa_bien_so(bien_so_text)
        if self.hang_uu_tien.roi_hang(bien_so):
            return True
        return self.hang_thuong.roi_hang(bien_so)

    def so_xe_cho(self):
        """Trả về (số xe hàng ưu tiên, số xe hàng thường)."""
        return (self.hang_uu_tien.size(), self.hang_thuong.size())
