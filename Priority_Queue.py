"""Implementing a priority queue using a binary heap ensures efficient insertion and extraction of tasks based on priority.
Building the heap structure allows tasks to be added or removed while maintaining the heap property through sifting up and down.
Modifying task priorities is handled by adjusting their positions in the heap and ensuring the heap remains balanced after each operation.
"""

# Creating a simple task container
from dataclasses import dataclass

@dataclass
class Task:
    task_id: str
    priority: int
    arrival_time: float = 0.0
    deadline: float = float("inf")

# Creating a binary heap based priority queue with optional max or min order
class PriorityQueueHeap:
    # Using init to set heap order and initialize storage
    def __init__(self, max_heap=True):
        self.max_heap = max_heap
        self.heap = []
        self.pos = {}

    # Defining a comparator that returns True when a should be above b
    def _above(self, a, b):
        return a.priority > b.priority if self.max_heap else a.priority < b.priority

    # Swapping two positions and updating index map
    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
        self.pos[self.heap[i].task_id] = i
        self.pos[self.heap[j].task_id] = j

    # Sifting up to restore heap order after a key increase in max heap or decrease in min heap
    def _sift_up(self, i):
        while i > 0:
            p = (i - 1) // 2
            if self._above(self.heap[i], self.heap[p]):
                self._swap(i, p)
                i = p
            else:
                break

    # Sifting down to restore heap order after extract or key decrease in max heap or increase in min heap
    def _sift_down(self, i):
        n = len(self.heap)
        while True:
            left = 2 * i + 1
            right = left + 1
            best = i
            if left < n and self._above(self.heap[left], self.heap[best]):
                best = left
            if right < n and self._above(self.heap[right], self.heap[best]):
                best = right
            if best == i:
                break
            self._swap(i, best)
            i = best

    # Inserting a new task and restoring heap order
    def insert(self, task: Task):
        if task.task_id in self.pos:
            raise ValueError("duplicate task id")
        self.heap.append(task)
        idx = len(self.heap) - 1
        self.pos[task.task_id] = idx
        self._sift_up(idx)

    # Extracting the top task according to configured heap order
    def extract_top(self) -> Task:
        if not self.heap:
            raise IndexError("extract from empty queue")
        self._swap(0, len(self.heap) - 1)
        top = self.heap.pop()
        self.pos.pop(top.task_id, None)
        if self.heap:
            self._sift_down(0)
        return top

    # Extracting the maximum priority task for convenience in max heap mode
    def extract_max(self) -> Task:
        if not self.max_heap:
            raise ValueError("extract_max on min heap")
        return self.extract_top()

    # Extracting the minimum priority task for convenience in min heap mode
    def extract_min(self) -> Task:
        if self.max_heap:
            raise ValueError("extract_min on max heap")
        return self.extract_top()

    # Increasing a key in max heap or decreasing a key in min heap and restoring heap order
    def increase_key(self, task_id: str, new_priority: int):
        if not self.max_heap:
            raise ValueError("increase_key not valid for min heap use decrease_key")
        i = self.pos.get(task_id)
        if i is None:
            raise KeyError("task not found")
        if new_priority < self.heap[i].priority:
            raise ValueError("new priority must be higher")
        self.heap[i].priority = new_priority
        self._sift_up(i)

    # Decreasing a key in max heap or increasing a key in min heap and restoring heap order
    def decrease_key(self, task_id: str, new_priority: int):
        if self.max_heap:
            i = self.pos.get(task_id)
            if i is None:
                raise KeyError("task not found")
            if new_priority > self.heap[i].priority:
                raise ValueError("new priority must be lower")
            self.heap[i].priority = new_priority
            self._sift_down(i)
        else:
            i = self.pos.get(task_id)
            if i is None:
                raise KeyError("task not found")
            if new_priority < self.heap[i].priority:
                raise ValueError("new priority must be higher")
            self.heap[i].priority = new_priority
            self._sift_up(i)

    # Checking if the queue is empty
    def is_empty(self) -> bool:
        return len(self.heap) == 0

# Testing the PriorityQueueHeap class with print statements
if __name__ == "__main__":
    # Creating a max heap priority queue
    pq = PriorityQueueHeap(max_heap=True)

    # Inserting tasks with different priorities
    pq.insert(Task(task_id="T1", priority=5))
    pq.insert(Task(task_id="T2", priority=8))
    pq.insert(Task(task_id="T3", priority=3))
    pq.insert(Task(task_id="T4", priority=10))

    # Extracting tasks based on highest priority (max-heap)
    print("Extracting tasks based on highest priority:")
    print(pq.extract_max())
    print(pq.extract_max())

    # Modifying priority of a task
    pq.increase_key("T1", 12)
    print("\nTask T1 after priority increase:", pq.extract_max())

    # Checking if the priority queue is empty
    print("\nIs the priority queue empty?", pq.is_empty())

    # Extracting remaining tasks only if the queue is not empty
    while not pq.is_empty():
        print("\nExtracting remaining task:", pq.extract_max())

    print("\nIs the priority queue empty?", pq.is_empty())
