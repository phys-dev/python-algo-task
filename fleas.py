import sys
from collections import deque

def solve():
    # Читаем все данные из стандартного ввода
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    N = int(input_data[0])
    M = int(input_data[1])
    S = int(input_data[2])
    T = int(input_data[3])
    Q = int(input_data[4])

    fleas = []
    idx = 5
    for _ in range(Q):
        x = int(input_data[idx])
        y = int(input_data[idx+1])
        fleas.append((x, y))
        idx += 2

    # Массив для хранения кратчайших расстояний от каждой клетки до кормушки
    # Изначально заполняем -1 (означает, что клетка еще не посещена)
    dist = [[-1] * M for _ in range(N)]

    # Координаты кормушки (переводим в 0-индексацию для удобства)
    start_x, start_y = S - 1, T - 1
    
    # Инициализируем BFS
    queue = deque([(start_x, start_y)])
    dist[start_x][start_y] = 0

    # Возможные ходы шахматного коня
    moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), 
             (1, -2), (1, 2), (2, -1), (2, 1)]

    # Запускаем поиск в ширину
    while queue:
        x, y = queue.popleft()
        
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            
            # Проверяем, что новая клетка находится в пределах доски и еще не посещена
            if 0 <= nx < N and 0 <= ny < M and dist[nx][ny] == -1:
                dist[nx][ny] = dist[x][y] + 1
                queue.append((nx, ny))

    total_distance = 0
    
    # Считаем сумму путей для всех блох
    for fx, fy in fleas:
        d = dist[fx - 1][fy - 1]
        if d == -1:
            # Если хотя бы одна блоха не может добраться до кормушки
            print(-1)
            return
        total_distance += d

    print(total_distance)

if __name__ == '__main__':
    solve()
