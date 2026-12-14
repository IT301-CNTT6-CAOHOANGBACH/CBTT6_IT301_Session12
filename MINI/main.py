import sys

from tram_sac import TramSac
from lich_sac import LichSac
from tien_sac import tien_sac
from do_hieu_nang import do_hieu_nang


def hien_thi_menu():
    print("===== VOLTGO STATION =====")
    print("1. Xe đến")
    print("2. Gọi xe")
    print("3. Xe rời hàng")
    print("4. Xem hàng chờ")
    print("5. Đặt lịch sạc")
    print("6. Hủy lịch sạc")
    print("7. Hoàn tác lịch sạc")
    print("8. Làm lại lịch sạc")
    print("9. Tính tiền sạc")
    print("10. Đo hiệu năng")
    print("0. Thoát")


def chay_menu():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    tram = TramSac()
    lich = LichSac()

    while True:
        hien_thi_menu()
        lua_chon = input("Chọn chức năng: ").strip()

        if lua_chon == "0":
            print("Tạm biệt.")
            break

        if lua_chon == "1":
            bien_so = input("Nhập biển số: ").strip()
            pin = input("Nhập mức pin (%): ").strip()
            try:
                pin = float(pin)
                thanh_cong, bien_so_da_chuan_hoa = tram.xe_den(bien_so, pin)
                if thanh_cong:
                    print("Đã thêm xe", bien_so_da_chuan_hoa, "vào hàng chờ.")
            except (ValueError, TypeError) as loi:
                print("Lỗi:", loi)

        elif lua_chon == "2":
            bien_so = tram.goi_xe()
            if bien_so is None:
                print("Hai hàng chờ đang rỗng.")
            else:
                print("Đã gọi xe", bien_so)

        elif lua_chon == "3":
            bien_so = input("Nhập biển số: ").strip()
            if tram.roi_hang(bien_so):
                print("Đã xóa xe khỏi hàng chờ.")
            else:
                print("Không tìm thấy xe.")

        elif lua_chon == "4":
            print("Hàng ưu tiên:", tram.hang_uu_tien.to_list())
            print("Hàng thường:", tram.hang_thuong.to_list())
            print("Tổng số xe chờ:", tram.so_xe_cho())

        elif lua_chon == "5":
            bien_so = input("Nhập biển số: ").strip()
            if lich.dat_lich(bien_so):
                print("Đặt lịch thành công.")
            else:
                print("Không thể đặt lịch: biển số trùng hoặc không hợp lệ.")

        elif lua_chon == "6":
            bien_so = input("Nhập biển số: ").strip()
            if lich.huy_lich(bien_so):
                print("Hủy lịch thành công.")
            else:
                print("Không tìm thấy lịch của xe.")

        elif lua_chon == "7":
            if lich.hoan_tac():
                print("Hoàn tác thành công.")
            else:
                print("Không có thao tác để hoàn tác.")

        elif lua_chon == "8":
            if lich.lam_lai():
                print("Làm lại thành công.")
            else:
                print("Không có thao tác để làm lại.")

        elif lua_chon == "9":
            kwh = input("Nhập số kWh: ").strip()
            try:
                kwh = float(kwh)
                tien = tien_sac(kwh)
                print("Tiền sạc: {:,.0f}đ".format(tien).replace(",", "."))
            except (ValueError, TypeError) as loi:
                print("Lỗi:", loi)

        elif lua_chon == "10":
            print("Đang đo hiệu năng...")
            for dong in do_hieu_nang():
                print(
                    "n={}: list={:.1f} ms, linked={:.1f} ms, deque={:.1f} ms".format(
                        dong[0], dong[1], dong[2], dong[3]
                    )
                )

        else:
            print("Lựa chọn không hợp lệ.")


def main():
    chay_menu()


if __name__ == "__main__":
    main()
