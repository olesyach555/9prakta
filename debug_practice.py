# debug_practice.py
import random
import time
import sys
from typing import List, Dict

class DataProcessor:
    def __init__(self):
        self.data_cache = {}
        self.processing_stats = {
            'total_processed': 0,
            'errors': 0,
            'cache_hits': 0
        }

    def generate_test_data(self, size: int = 1000) -> List[int]:
        """Генерация тестовых данных с преднамеренными особенностями"""
        data = []
        for i in range(size):
            # Специальные случаи для отладки
            if i % 50 == 0:
                data.append(-1)  # Отрицательные значения
            elif i % 33 == 0:
                data.append(0)   # Нулевые значения
            else:
                data.append(random.randint(1, 1000))
        return data

    def process_numbers(self, numbers: List[int]) -> float:
        """Основная функция обработки с потенциальными ошибками"""
        print("Начало обработки чисел...")

        total = 0
        valid_count = 0

        # ЗАДАНИЕ 2: Установите точку останова на следующей строке
        for i, number in enumerate(numbers):
            # ЗАДАНИЕ 3: Установите условную точку останова (number < 0)
            processed_value = self._complex_calculation(number, i)

            if processed_value is not None:
                total += processed_value
                valid_count += 1

            self.processing_stats['total_processed'] += 1

        # ЗАДАНИЕ 4: Установите точку останова здесь
        if valid_count == 0:
            return 0.0

        average = total / valid_count
        print(f"Обработка завершена. Среднее: {average}")
        return average

    def _complex_calculation(self, x: int, index: int) -> float:
        """Сложные вычисления для демонстрации отладки"""
        # ЗАДАНИЕ 5: Установите точку останова с условием (index == 50)

        # Проверка специальных случаев
        if x < 0:
            print(f"Обнаружено отрицательное число: {x} на позиции {index}")
            return None
        elif x == 0:
            # Исправлено: Обработка деления на ноль
            self.processing_stats['errors'] += 1
            print(f"Обнаружен ноль на позиции {index}, который вызовет ошибку.")
            return None

        # Использование кэша
        if x in self.data_cache:
            self.processing_stats['cache_hits'] += 1
            return self.data_cache[x]

        # Оптимизировано: Удалена ненужная задержка

        # Рекурсивные вызовы для демонстрации стека
        if x > 500:
            result = self._recursive_operation(x, 3)
        else:
            result = x ** 1.5 + self._helper_calculation(x)

        # Кэширование результата
        self.data_cache[x] = result
        return result

    def _recursive_operation(self, x: int, depth: int) -> float:
        """Рекурсивная функция для анализа стека вызовов"""
        if depth == 0:
            return x * 0.1

        # ЗАДАНИЕ 6: Установите точку останова здесь
        recursive_result = self._recursive_operation(x // 2, depth - 1)
        return x + recursive_result

    def _helper_calculation(self, x: int) -> float:
        """Вспомогательная функция"""
        return (x % 10) * 2.5

def memory_intensive_function():
    """Функция с интенсивным использованием памяти"""
    large_data = []
    for i in range(100):
        # Создание больших структур данных
        matrix = [[0] * 100 for _ in range(100)]
        large_data.append(matrix)

    # Исправлено: Удалена глобальная переменная, чтобы избежать утечек памяти
    return sum(len(item) for item in large_data)

def main():
    """Основная функция приложения"""
    print("=== ПРАКТИКА ОТЛАДКИ В VS CODE ===")

    processor = DataProcessor()

    # Генерация тестовых данных
    test_data = processor.generate_test_data(200)
    print(f"Сгенерировано {len(test_data)} тестовых элементов")

    # Основная обработка
    try:
        result = processor.process_numbers(test_data)
        print(f"Финальный результат: {result}")
        print(f"Статистика обработки: {processor.processing_stats}")

    except Exception as e:
        print(f"Произошла ошибка: {e}")
        # ЗАДАНИЕ 7: Установите точку останова на исключения

    # Тест использования памяти
    print("\nТест использования памяти...")
    memory_result = memory_intensive_function()
    print(f"Результат теста памяти: {memory_result}")

if __name__ == "__main__":
    main()
