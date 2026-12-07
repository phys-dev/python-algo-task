import sys

def main():
    # Считываем все данные из стандартного ввода
    data = sys.stdin.read().split()
    if not data:
        return

    # Находим середину, чтобы разделить данные на два списка
    mid = len(data) // 2
    
    # Преобразуем в множества (sets) для быстрого поиска пересечений
    set1 = set(map(int, data[:mid]))
    set2 = set(map(int, data[mid:]))

    # Находим общие элементы, сортируем их и выводим
    common = sorted(set1 & set2)
    
    print(*common)

if __name__ == '__main__':
    main()
