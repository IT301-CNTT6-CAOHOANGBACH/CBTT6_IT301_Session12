import timeit
from collections import deque

from ctdl import LinkedQueue


def do_hieu_nang():
    kich_thuoc = [20000, 40000, 80000]
    ket_qua = []

    for n in kich_thuoc:
        du_lieu_list = list(range(n))
        du_lieu_queue = LinkedQueue()
        du_lieu_deque = deque(range(n))
        index = 0
        while index < n:
            du_lieu_queue.enqueue(index)
            index += 1

        def xoa_list():
            while du_lieu_list:
                du_lieu_list.pop(0)

        def xoa_queue():
            while not du_lieu_queue.is_empty():
                du_lieu_queue.dequeue()

        def xoa_deque():
            while du_lieu_deque:
                du_lieu_deque.popleft()

        ms_list = round(timeit.timeit(xoa_list, number=1) * 1000, 1)
        ms_linked = round(timeit.timeit(xoa_queue, number=1) * 1000, 1)
        ms_deque = round(timeit.timeit(xoa_deque, number=1) * 1000, 1)
        ket_qua.append([n, ms_list, ms_linked, ms_deque])

    return ket_qua
