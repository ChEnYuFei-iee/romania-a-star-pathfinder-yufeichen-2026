# 1. 定义地图数据
graph = {
    'Arad': {'Zerind': 75, 'Sibiu': 140, 'Timisoara': 118},
    'Zerind': {'Arad': 75, 'Oradea': 71},
    'Oradea': {'Zerind': 71, 'Sibiu': 151},
    'Sibiu': {'Arad': 140, 'Oradea': 151, 'Fagaras': 99, 'Rimnicu Vilcea': 80},
    'Timisoara': {'Arad': 118, 'Lugoj': 111},
    'Lugoj': {'Timisoara': 111, 'Mehadia': 70},
    'Mehadia': {'Lugoj': 70, 'Drobeta': 75},
    'Drobeta': {'Mehadia': 75, 'Craiova': 120},
    'Craiova': {'Drobeta': 120, 'Rimnicu Vilcea': 146, 'Pitesti': 138},
    'Rimnicu Vilcea': {'Sibiu': 80, 'Craiova': 146, 'Pitesti': 97},
    'Fagaras': {'Sibiu': 99, 'Bucharest': 211},
    'Pitesti': {'Rimnicu Vilcea': 97, 'Craiova': 138, 'Bucharest': 101},
    'Bucharest': {'Fagaras': 211, 'Pitesti': 101, 'Urziceni': 85, 'Giurgiu': 90},
    'Giurgiu': {'Bucharest': 90},
    'Urziceni': {'Bucharest': 85, 'Hirsova': 98, 'Vaslui': 142},
    'Hirsova': {'Urziceni': 98, 'Eforie': 86},
    'Eforie': {'Hirsova': 86},
    'Vaslui': {'Urziceni': 142, 'Iasi': 92},
    'Iasi': {'Vaslui': 92, 'Neamt': 87},
    'Neamt': {'Iasi': 87}
}

# 2. 定义启发式距离
heuristic = {
    'Arad': 366, 'Bucharest': 0, 'Craiova': 160, 'Drobeta': 242,
    'Eforie': 161, 'Fagaras': 178, 'Giurgiu': 77, 'Hirsova': 151,
    'Iasi': 226, 'Lugoj': 244, 'Mehadia': 241, 'Neamt': 234,
    'Oradea': 380, 'Pitesti': 98, 'Rimnicu Vilcea': 193, 'Sibiu': 253,
    'Timisoara': 329, 'Urziceni': 80, 'Vaslui': 199, 'Zerind': 374
}

def star_search(start, goal):
    # 开放列表：存储(当前f值, 当前城市, 累计g值, 路径)
    open_list = [(heuristic[start], start, 0, [start])]
    # 闭合列表：存储已访问的城市及最小g值
    closed_list = {}

    while open_list:
        # 按f值升序排序，取f最小的节点
        open_list.sort()
        current_f, current_city, current_g, path = open_list.pop(0)

        # 到达终点，返回路径和总距离
        if current_city == goal:
            return path, current_g

        # 若当前城市已在闭合列表且g值更大，跳过
        if current_city in closed_list and closed_list[current_city] <= current_g:
            continue
        closed_list[current_city] = current_g

        # 遍历邻居节点
        for neighbor, distance in graph[current_city].items():
            new_g = current_g + distance
            new_f = new_g + heuristic[neighbor]
            new_path = path + [neighbor]
            open_list.append((new_f, neighbor, new_g, new_path))

    # 无路径
    return None, None

# 3. 执行A*算法
start_city = 'Arad'
goal_city = 'Bucharest'
path, total_distance = star_search(start_city, goal_city)

# 4. 输出结果
print(f"最优路径：{' → '.join(path)}")
print(f"总实际距离：{total_distance} km")