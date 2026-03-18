def mini(arr):
    minimum = arr[0]
    for x in arr:
        if x < minimum:
            minimum = x
    return minimum


class Node: 
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):

        if self.root is None:
            self.root = Node(key)
            return

        current = self.root

        while True:

            if key < current.key:

                if current.left is None:
                    current.left = Node(key)
                    return

                current = current.left

            else:

                if current.right is None:
                    current.right = Node(key)
                    return

                current = current.right

    def find_min(self):

        current = self.root

        while current.left is not None:
            current = current.left

        return current.key

class MinHeap:

    def __init__(self):
        self.heap = []

    def build_heap(self, arr):     # построение кучи
        if len(arr) == 0:
            raise ValueError("массив пустой")

        self.heap = arr.copy()
        for i in range(len(self.heap)//2 - 1, -1, -1):
            self.heapify(i)

    def heapify(self, i):

        smallest = i
        left = 2*i + 1
        right = 2*i + 2
        n = len(self.heap)

        if left < n and self.heap[left] < self.heap[smallest]:
            smallest = left

        if right < n and self.heap[right] < self.heap[smallest]:
            smallest = right

        if smallest != i:
            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            self.heapify(smallest)

    def get_min(self):
        return self.heap[0]



data_input = input("Введите числа через пробел: ").split()

if len(data_input) == 0:
    raise ValueError("Массив пустой")

data = []

for x in data_input:
    try:
        data.append(float(x))
    except ValueError:
        raise ValueError("Можно вводить только числа")

print("Массив:", data)
print("Минимум в массиве:", mini(data))

bst = BST()
for x in data:
    bst.insert(x)
print("Минимум в BST:", bst.find_min())

heap = MinHeap()
heap.build_heap(data)
print("Куча:", heap.heap)
print("Минимум:", heap.get_min())



# В массиве поиск минимума требует полного прохода — O(n).
# В BST минимум находится проходом по левым узлам — O(h)
# В min-heap минимальный элемент всегда находится в корне, поэтому поиск выполняется за O(1).