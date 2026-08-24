import json
import os


class PriorityQueue:

    def __init__(self, file_name="queue.json"):
        self.file_name = file_name
        self.queue = []
        self.load_data()

    def load_data(self):
        if os.path.exists(self.file_name):
            with open(self.file_name, "r") as file:
                self.queue = json.load(file)

    def save_data(self):
        with open(self.file_name, "w") as file:
            json.dump(self.queue, file, indent=4)

    def is_empty(self):
        return len(self.queue) == 0

    def insert(self, item, priority):
        if not isinstance(priority, int):
            return False
        for task in self.queue:
            if task["item"] == item:
                return False

        new_item = {
            "item": item,
            "priority": priority
        }

        self.queue.append(new_item)

        self.queue.sort(
            key=lambda x: x["priority"],
            reverse=True
        )

        self.save_data()
        return True

    def peek(self):
        if not self.queue:
            return None

        return self.queue[0]

    def dequeue(self):
        if not self.queue:
            return None

        item = self.queue.pop(0)
        self.save_data()

        return item

    def update_priority(self, item, new_priority):
        for task in self.queue:
            if task["item"] == item:
                task["priority"] = new_priority

                self.queue.sort(
                    key=lambda x: x["priority"],
                    reverse=True
                )

                self.save_data()
                return True

        return False

    def remove(self, item):
        for task in self.queue:
            if task["item"] == item:
                self.queue.remove(task)
                self.save_data()
                return True

        return False

if __name__ == "__main__":
    queue = PriorityQueue()

    print("Insert Task A:", queue.insert("Task A", 5))
    print("Insert Task B:", queue.insert("Task B", 10))
    print("Insert Task C:", queue.insert("Task C", 2))

    print("Queue:", queue.queue)

    print("Peek:", queue.peek())

    print("Dequeue:", queue.dequeue())

    print("Queue after dequeue:", queue.queue)

    print("Update Task C:", queue.update_priority("Task C", 15))

    print("Queue after update:", queue.queue)

    print("Remove Task C:", queue.remove("Task C"))

    print("Queue after remove:", queue.queue)

    print("Is Empty:", queue.is_empty())