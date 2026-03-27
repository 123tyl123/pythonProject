import heapq
import math

class PuzzleNode:
    def __init__(self, board, g, parent=None, m=3):
        self.board = board  # 扁平化的列表
        self.m = m          # 维度
        self.g = g          # 起点到当前的代价
        self.h = self.calculate_manhattan()
        self.f = self.g + self.h
        self.parent = parent

    def calculate_manhattan(self):
        """计算曼哈顿距离"""
        distance = 0
        goal_state = list(range(1, self.m**2)) + [0] # 假设目标是 1,2,3...0
        for i in range(len(self.board)):
            val = self.board[i]
            if val != 0:
                target_idx = goal_state.index(val)
                curr_r, curr_c = divmod(i, self.m)
                targ_r, targ_c = divmod(target_idx, self.m)
                distance += abs(curr_r - targ_r) + abs(curr_c - targ_c)
        return distance

    def __lt__(self, other):
        return self.f < other.f

def get_inversions(arr):
    """计算逆序对"""
    inv_count = 0
    flat_list = [x for x in arr if x != 0]
    for i in range(len(flat_list)):
        for j in range(i + 1, len(flat_list)):
            if flat_list[i] > flat_list[j]:
                inv_count += 1
    return inv_count

def is_solvable(start, m):
    """判断M*M数码是否有解"""
    inv_count = get_inversions(start)
    if m % 2 != 0:
        # M为奇数：逆序对为偶数则有解（假设目标态逆序对为0）
        return inv_count % 2 == 0
    else:
        # M为偶数：(逆序对 + 空格从底向上计数的行号) 的奇偶性
        blank_idx = start.index(0)
        blank_row_from_bottom = m - (blank_idx // m)
        return (inv_count + blank_row_from_bottom) % 2 != 0

def get_neighbors(node):
    """扩展当前节点的相邻节点"""
    neighbors = []
    m = node.m
    idx = node.board.index(0)
    r, c = divmod(idx, m)
    
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)] # 上, 下, 左, 右
    for dr, dc in moves:
        nr, nc = r + dr, c + dc
        if 0 <= nr < m and 0 <= nc < m:
            new_idx = nr * m + nc
            new_board = list(node.board)
            new_board[idx], new_board[new_idx] = new_board[new_idx], new_board[idx]
            neighbors.append(PuzzleNode(new_board, node.g + 1, node, m))
    return neighbors

def solve(start_board, m):
    if not is_solvable(start_board, m):
        return None, 0, 0

    start_node = PuzzleNode(start_board, 0, None, m)
    open_list = [start_node]
    closed_set = set()
    nodes_created = 1
    nodes_searched = 0

    while open_list:
        current_node = heapq.heappop(open_list)
        nodes_searched += 1

        if current_node.h == 0: # 到达目标
            path = []
            while current_node:
                path.append(current_node.board)
                current_node = current_node.parent
            return path[::-1], nodes_created, nodes_searched

        closed_set.add(tuple(current_node.board))

        for neighbor in get_neighbors(current_node):
            if tuple(neighbor.board) in closed_set:
                continue
            heapq.heappush(open_list, neighbor)
            nodes_created += 1
    return None, nodes_created, nodes_searched

def print_board(board, m):
    for i in range(0, len(board), m):
        print(" ".join(f"{x:2d}" for x in board[i:i+m]))
    print("-" * (m*3))

# --- 任务2 & 3: 三种输入方式实现 ---
def get_input(m):
    print(f"请选择输入方式 (M={m}):")
    print("1. 随机生成")
    print("2. 一行输入 (空格隔开)")
    print("3. M行M列矩阵输入")
    choice = input("选择: ")
    
    if choice == '1':
        import random
        base = list(range(m**2))
        random.shuffle(base)
        return base
    elif choice == '2':
        data = input(f"请输入{m**2}个数字: ").split()
        return [int(x) for x in data]
    else:
        board = []
        for i in range(m):
            row = input(f"请输入第{i+1}行: ").split()
            board.extend([int(x) for x in row])
        return board

if __name__ == "__main__":
    # 任务4：修改M即可完成15数码调试
    M = int(input("请输入维度M (3代表8数码, 4代表15数码): "))
    start_state = get_input(M)
    
    print("\n起始状态:")
    print_board(start_state, M)
    
    result, created, searched = solve(start_state, M)
    
    if result:
        print(f"搜索成功！")
        print(f"共创建节点: {created}, 搜索节点: {searched}, 步数: {len(result)-1}")
        for step, board in enumerate(result):
            print(f"Step {step}:")
            print_board(board, M)
    else:
        print("该状态无解！")