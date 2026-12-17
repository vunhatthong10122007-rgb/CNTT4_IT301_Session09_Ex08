"""Băng chuyền đóng gói ở kho Tiki: hàng đợi cài bằng chuỗi nút có head và tail."""


class PackingLine:
    """Băng chuyền đóng gói ở kho Tiki: đơn vào trước được đóng gói trước."""

    class _Node:
        """Một nút lưu đơn hàng và con trỏ tới nút kế tiếp."""

        __slots__ = ("value", "next")

        def __init__(self, value):
            self.value = value
            self.next = None

    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def enqueue(self, order):
        node = self._Node(order)
        if self._tail is None:
            self._head = node
            self._tail = node
        else:
            self._tail.next = node
            self._tail = node
        self._size += 1

    def dequeue(self):
        if self._head is None:
            return None
        value = self._head.value
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return value

    def peek(self):
        if self._head is None:
            return None
        return self._head.value

    def take_batch(self, k):
        batch = []
        for _ in range(k):
            if self._head is None:
                break
            batch.append(self.dequeue())
        return batch

    def size(self):
        return self._size


if __name__ == "__main__":
    line = PackingLine()
    for code in ("TK201", "TK202", "TK203", "TK204"):
        line.enqueue(code)
    print("Đơn tiếp theo:", line.peek())
    print("Lô 3 đơn:", line.take_batch(3))
    print("Lô 3 đơn tiếp:", line.take_batch(3), "| còn:", line.size())
    big = PackingLine()
    for k in range(200000):
        big.enqueue(f"TK{k}")
    print("200.000 đơn, đơn tiếp theo:", big.peek(), "| lô 2 đơn:", big.take_batch(2))
