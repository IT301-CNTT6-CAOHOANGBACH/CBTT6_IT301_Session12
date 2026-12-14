from collections import deque
import math

from ctdl import LinkedQueue
from lich_sac import chuan_hoa_bien_so


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self.lich_su_goi = deque(maxlen=5)
        self.so_uu_lien_tiep = 0

        # Tên thay thế để tương thích với các biến thể starter-kit.
        self.uu_tien = self.hang_uu_tien
        self.thuong = self.hang_thuong

    def xe_den(self, bien_so, pin):
        bien_so = chuan_hoa_bien_so(bien_so)
        if bien_so == "":
            raise ValueError("biển số không hợp lệ")
        if isinstance(pin, bool) or not isinstance(pin, (int, float)):
            raise ValueError("pin phải từ 0 đến 100")
        if not math.isfinite(pin):
            raise ValueError("pin phải từ 0 đến 100")
        if pin < 0 or pin > 100:
            raise ValueError("pin phải từ 0 đến 100")

        if self._xe_co_trong_hang(bien_so):
            raise ValueError("xe đã có trong hàng chờ")

        if pin < 20:
            self.hang_uu_tien.enqueue(bien_so)
            return True, bien_so
        self.hang_thuong.enqueue(bien_so)
        return True, bien_so

    def _xe_co_trong_hang(self, bien_so):
        current = self.hang_uu_tien.head
        while current is not None:
            if current.value == bien_so:
                return True
            current = current.next
        current = self.hang_thuong.head
        while current is not None:
            if current.value == bien_so:
                return True
            current = current.next
        return False

    def goi_xe(self):
        if not self.hang_uu_tien.is_empty() and (
            self.so_uu_lien_tiep < 3
        ):
            bien_so = self.hang_uu_tien.dequeue()
            self.so_uu_lien_tiep += 1
        elif not self.hang_thuong.is_empty():
            bien_so = self.hang_thuong.dequeue()
            self.so_uu_lien_tiep = 0
        elif not self.hang_uu_tien.is_empty():
            bien_so = self.hang_uu_tien.dequeue()
            self.so_uu_lien_tiep += 1
        else:
            return None

        self.lich_su_goi.append(bien_so)
        return bien_so

    def roi_hang(self, bien_so):
        bien_so = chuan_hoa_bien_so(bien_so)
        if self.hang_uu_tien.roi_hang(bien_so):
            return True
        return self.hang_thuong.roi_hang(bien_so)

    def so_xe_cho(self):
        return self.hang_uu_tien.size() + self.hang_thuong.size()

