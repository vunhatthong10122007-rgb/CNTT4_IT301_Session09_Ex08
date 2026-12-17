"""Băng chuyền đóng gói ở kho Tiki: hàng đợi cài bằng chuỗi nút có head và tail."""
class PackingLine:
    # Băng chuyền đóng gói ở kho Tiki: đơn vào trước được đóng gói trước.
    # Bản cài bằng chuỗi nút [giá trị, nút tiếp] có head và tail.
    # peek() là đơn sẽ được đóng gói tiếp theo; take_batch(k) lấy tối đa k đơn theo thứ tự;
    # rỗng thì peek() trả None, take_batch trả list rỗng.
    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def enqueue(self, order):
        node = [order, None]
        if self._tail is None:
            self._head = node
            self._tail = node
        else:
            self._tail[1] = node
            self._tail = node
        self._size += 1

    def dequeue(self):
        if self._head is None:
            return None
        order = self._head[0]
        self._head = self._head[1]
        if self._head is None:
            self._tail = None
        self._size -= 1
        return order

    def peek(self):
        if self._head is None:
            return None
        return self._head[0]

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
