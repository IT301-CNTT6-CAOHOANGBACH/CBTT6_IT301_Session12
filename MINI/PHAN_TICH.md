# PHAN TICH VA KIEM THU

## 1. Cau truc du lieu va ly do lua chon

### LinkedQueue
- Luu tru bang linked list voi `head`, `tail`, `_size`.
- `enqueue` va `dequeue` them/lay o hai dau list nen dat do phuc tap O(1).
- `roi_hang` duyet tu `head` de tim gia tri can xoa, do do O(n).
- Khong dung `list` hoac `deque` ben trong hang doi.

### LinkedStack
- `head` la dinh stack va moi node chi tro den node tiep theo.
- Push, pop, peek, clear va is_empty deu O(1).
- Duoc dung cho lich su va lich lam lai cua lich sac.

### LichSac
- `ds_lich` dung list de luu lich; moi bien so chi xuat hien mot lan.
- `_lich_su` va `_lam_lai` dung LinkedStack, moi mot stack luu ban sao trang thai truoc sau thao tac.
- Dat/huy can tao ban sao trang thai, hoan tac dua ve ban can luu, lam lai lay lai trang thai da hoan tac.
- Dat/huy moi thanh cong xoa toan bo lich lam lai.

### Hai hang cho cua TramSac
- Moi hang dung LinkedQueue de duy tri FIFO.
- Queue giup enqueue/dequeue va dem xe theo O(1).
- Tim/kiem tra xem xe co trong hang duyet linked list O(n).

### Lich su goi xe
- Dung `deque(maxlen=5)` de chi giu 5 xe gan nhat va tu dong loai xe cu nhat.

## 2. Big-O

| Phuong thuc | Big-O |
|---|---|
| LinkedQueue.enqueue/dequeue/peek | O(1) |
| LinkedQueue.size/is_empty | O(1) |
| LinkedQueue.to_list/roi_hang | O(n) |
| LinkedStack.push/pop/peek/clear/size/is_empty | O(1) |
| LichSac.dat_lich/huy_lich | O(n) cho kiem tra va copy danh sach |
| LichSac.hoan_tac/lam_lai | O(n) khi copy ban sao trang thai |
| TramSac.xe_den | O(n) de kiem tra trung |
| TramSac.goi_xe/so_xe_cho | O(1) |
| TramSac.roi_hang | O(n) cho moi queue |
| tien_sac | O(1) ve do sau cua cac nhanh truc tiep bang de quy |
| bo_phien_xong | O(n) |

## 3. Tinh tien bang de quy

`tien_sac(kwh)` giam dan theo cac muc:
- kWh <= 10: tinh bang gia 3500.
- kWh <= 30: tinh 10 kWh dau bang de quy/tinh muc gia 10, roi cong phan con lai o muc 4000.
- kWh > 30: tinh 30 kWh dau bang de quy, roi cong phan con lai o muc 4500.

Ham khong dung vong lap, comprehension, sum, map hay reduce.

## 4. Ket qua do hieu nang FR-09

May chay: Python 3.12 tren Windows.
Moi lan do dung `timeit(..., number=1)` sau khi da tao san du lieu.

| n | list.pop(0) (ms) | LinkedQueue.dequeue (ms) | deque.popleft (ms) |
|---:|---:|---:|---:|
| 20.000 | 428.4 | 4.3 | 0.7 |
| 40.000 | 1779.7 | 8.1 | 1.0 |
| 80.000 | 7146.7 | 17.9 | 2.6 |

Khi n tang gap doi, list.pop(0) tang rat manh vi cac phan tu sau phai dich chuyen.
LinkedQueue va deque co thoi gian o muc thap va phu hop voi thao tac FIFO.
Moi ket qua co the thay doi giua cac lan do do bo nho va tan so CPU.

## 5. Phan tich ba ham ai_*

Workspace ban dau khong co ma starter de xac dinh ba ham ai_* cu the. Do mot bo ham kiem thu co san da duoc bo sung:

1. `ai_loc_phien(ds_phien)` — giu lai bo loc chong trang thai "xong"; chi goi `bo_phien_xong`, phan tach va tai su dung.
2. `ai_dem_theo_trang_thai(ds_phien)` — dem theo tung trang thai bang duyet tuyen tinh. Khong dung dict/set lam tra cuu nhanh.
3. `ai_thong_ke(ds_phien)` — wrapper tra ve bang dem theo trang thai; khong loai bo du lieu dau vao.

`bo_phien_xong` la ham chinh can giu lai vi no thoa man FR-11 truc tiep.
Khong thay doi danh sach/trang thai dau vao va luon tao list moi theo dung thu tu goc.

## 6. Kiem thu

- Bo test public va test cua toi: `python -m pytest -q`.
- Ket qua cuoi: 9 test passed.
- Da kiem tra:
  - Queue rong, mot phan tu, nhieu phan tu, xoa giua va dau.
  - Stack rong, mot phan tu, clear.
  - Lich trung, huy mot phan tu, hoan tac lam lai va thao tac moi sau hoan tac.
  - Chon uu tien va xoay thuc te sau 3 xe uu tien.
  - Tinh tien cac moc 10, 30, 35 kWh.

