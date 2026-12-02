"""Моделирование обработки задач с помощью очереди"""

from queue_ import Queue


def process_tasks(tasks):

    q = Queue()
    for task in tasks:
        q.enqueue(task)

    current_time = 0
    results = []
    while not q.is_empty():
        name, duration = q.dequeue()
        current_time += duration
        results.append((name, current_time))
        print(f"Задача '{name}' начата в t={current_time - duration} с, "
              f"завершена в t={current_time} с")
    return results


if __name__ == "__main__":
    tasks = [
        ("Задача A", 5),
        ("Задача B", 3),
        ("Задача C", 8),
        ("Задача D", 2),
    ]
    print("Список задач:", tasks)
    print("--- Обработка очереди ---")
    finished = process_tasks(tasks)
    print("--- Итог ---")
    for name, finish_time in finished:
        print(f"{name}: завершена в t = {finish_time} с")
