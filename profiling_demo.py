# profiling_demo.py
import cProfile
import pstats
import io
from debug_practice import DataProcessor

def performance_test():
    """Тестирование производительности"""
    processor = DataProcessor()

    # Тест с разными размерами данных
    test_sizes = [100, 500, 1000]

    for size in test_sizes:
        print(f"\n--- Тест с {size} элементами ---")

        # Создание профилировщика
        profiler = cProfile.Profile()
        profiler.enable()

        # Генерация и обработка данных
        test_data = processor.generate_test_data(size)
        result = processor.process_numbers(test_data)

        profiler.disable()

        # Анализ результатов
        s = io.StringIO()
        stats = pstats.Stats(profiler, stream=s)
        stats.sort_stats(pstats.SortKey.CUMULATIVE)
        stats.print_stats(10)  # Топ-10 функций

        print(f"Результат: {result}")
        print("Статистика производительности:")
        print(s.getvalue())

if __name__ == "__main__":
    performance_test()
