from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac
from tien_sac import tien_sac


def test_linked_queue_empty_and_singleton():
    queue = LinkedQueue()
    try:
        queue.peek()
        assert False
    except IndexError as loi:
        assert str(loi) == "hàng đợi rỗng"

    queue.enqueue("A")
    assert queue.peek() == "A"
    assert queue.tail is queue.head
    assert queue.dequeue() == "A"
    assert queue.head is None
    assert queue.tail is None
    assert queue.size() == 0


def test_linked_queue_remove_first_and_middle():
    queue = LinkedQueue()
    queue.enqueue("A")
    queue.enqueue("B")
    queue.enqueue("C")
    assert queue.roi_hang("B") is True
    assert queue.to_list() == ["A", "C"]
    assert queue.tail.value == "C"
    assert queue.roi_hang("A") is True
    assert queue.to_list() == ["C"]
    assert queue.roi_hang("C") is True
    assert queue.tail is None
    assert queue.size() == 0


def test_linked_stack_boundaries():
    stack = LinkedStack()
    try:
        stack.pop()
        assert False
    except IndexError as loi:
        assert str(loi) == "ngăn xếp rỗng"
    stack.push(1)
    stack.push(2)
    assert stack.peek() == 2
    assert stack.pop() == 2
    assert stack.pop() == 1
    stack.push(3)
    stack.clear()
    assert stack.size() == 0
    assert stack.is_empty()


def test_lich_sac_duplicate_and_cancel():
    lich = LichSac()
    assert lich.dat_lich(" 29a-12345 ") is True
    assert lich.dat_lich("29A12345") is False
    assert lich.ds_lich == ["29A12345"]
    assert lich.huy_lich("29-A12345") is True
    assert lich.ds_lich == []
    assert lich.huy_lich("29A12345") is False


def test_lich_sac_undo_redo():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() is True
    assert lich.ds_lich == ["A"]
    assert lich.lam_lai() is True
    assert lich.ds_lich == ["A", "B"]


def test_lich_sac_new_action_clears_redo():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.hoan_tac()
    assert lich.lam_lai() is True
    lich.hoan_tac()
    lich.dat_lich("C")
    assert lich.lam_lai() is False
    assert lich.ds_lich == ["A", "C"]


def test_tram_priority_and_fair_rotation():
    tram = TramSac()
    tram.xe_den("u1", 10)
    tram.xe_den("u2", 15)
    tram.xe_den("u3", 18)
    tram.xe_den("n1", 20)
    tram.xe_den("n2", 80)
    assert tram.goi_xe() == "U1"
    assert tram.goi_xe() == "U2"
    assert tram.goi_xe() == "U3"
    assert tram.goi_xe() == "N1"
    assert tram.goi_xe() == "N2"
    assert tram.goi_xe() is None


def test_tram_remove_and_duplicate():
    tram = TramSac()
    tram.xe_den(" 30a-11111 ", 50)
    assert tram.roi_hang("30A11111") is True
    assert tram.so_xe_cho() == 0
    tram.xe_den("30A11111", 50)
    try:
        tram.xe_den("30-A11111", 50)
        assert False
    except ValueError as loi:
        assert str(loi) == "xe đã có trong hàng chờ"


def test_tien_sac_recursive_tiers():
    assert tien_sac(10) == 35000
    assert tien_sac(30) == 115000
    assert tien_sac(35) == 137500
