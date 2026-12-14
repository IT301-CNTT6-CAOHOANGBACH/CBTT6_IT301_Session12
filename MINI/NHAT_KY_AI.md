# NHAT KY SU DUNG AI

## 1. Cong cu AI
- AI assistant: Copilot SDK trong VS Code.
- Python fact-grounded coding skill: huong dan thu thap bang chung va xac minh runtime.

## 2. Cong viec AI ho tro
- Kiem tra workspace va danh sach file starter.
- Thiet ke LinkedQueue, LinkedStack, LichSac va TramSac.
- Viet menu dong lenh va cac ham tinh tien, do hieu nang.
- Viet test_cua_toi va tai lieu phan tich.
- Xay dung ham bo loc phien cho FR-11.
- Chay pytest, benchmark va smoke-test menu.

## 3. Noi dung code AI de xuat
- Lop Node va LinkedQueue voi head/tail/_size.
- LinkedStack voi head la dinh stack.
- LichSac dung snapshot va hai LinkedStack cho hoan tac/lam lai.
- TramSac dung hai LinkedQueue va deque(maxlen=5).
- Tien sac dung ham de quy theo tung bac.
- Ham bo_phien_xong duyet mot lan va tao list moi.

## 4. Chinh sua sau kiem chung
- Workspace thuc te khong chua file starter; du an duoc tao lai theo cau truc va API yeu cau.
- Bao gom check pin/ kWh la bool va gia tri vo han.
- Sua ham tien_sac sau kiem tra ban dau de lap lai dung cong thuc cac bac gia.
- Reconfigure stdout sang UTF-8 trong main.py de menu hien thi tieng Viet dung tren Windows.
- Thay bo dem bang dict trong ham phan tich bo sung bang duyet list de giam rui ro dung dict lam tra cuu nhanh.

## 5. Loi AI tung phat hien va cach sua
- Mot phien ban dau cua tien_sac co logic tham chieu de quy nhung tinh sai muc gia; da thay bang de quy tinh tong theo tung muc va kiem tra tren moc 35 kWh.
- Terminal Windows da thu ten tieng Viet sai encoding; da dong bo stdout sang UTF-8 va thu lai menu.
- Starter-kit khong ton tai trong thu muc lam viec; khong gia dinh file ma nguon va da xay dung cac module theo cac yeu cau FR.

## 6. Cach kiem chung
- Chay `python -m pytest -q`.
- Chay benchmark rieng `do_hieu_nang()`.
- Chay main voi input 0 va input khong hop le de dam bao menu khong thoat ngoai lua chon 0.
- Kiem tra truc tiep cac ngoai le Queue/Stack bang try/except va assert.
- Kiem tra cac truong hop bi bien: danh sach rong, mot phan tu, nhieu phan tu, thao tac moi sau undo.

## 7. Truong hop bien da dung
- Queue/Stack rong.
- Queue chi mot phan tu.
- Xoa dau, giua va cuoi queue.
- Huy lich mot phan tu va lich nhieu phan tu.
- Trung bien so sau khi chuan hoa ky tu.
- Pin -1, 101, nan va khong phai so.
- kWh am, nan va vo cuc.
- Sau hoan tac ma dat lich moi thi lich lam lai bi xoa.
