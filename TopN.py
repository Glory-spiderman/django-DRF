import heapq
import timeit

import random


def find_top_n(data_stream, n=5):
    heap = []
    for data in data_stream:
        if len(heap) < n:
            heapq.heappush(heap, data)
        else:
            if data > heap[0]:
                heapq.heapreplace(heap, data)
    return sorted(heap, reverse=True)


def for_top_n(data_stream, n=5):
    sorted_data = sorted(data_stream, reverse=True)
    return sorted_data[:n]


data_size = 100000  # 增加数据量
data1 = [random.randint(0, 1000000) for _ in range(data_size)]
data2 = data1.copy()


def main():
    # 测试 find_top_n
    time1 = timeit.timeit(lambda: find_top_n(data1), number=100)
    print(f"find_top_n average time: {time1 / 100:.10f} seconds")

    # 测试 for_top_n
    time2 = timeit.timeit(lambda: for_top_n(data2), number=100)
    print(f"for_top_n average time: {time2 / 100:.10f} seconds")


if __name__ == '__main__':
    main()
