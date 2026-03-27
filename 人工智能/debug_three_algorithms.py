import random
import time

# ==================== 调试工具函数 ====================

def debug_print(msg, level="INFO"):
    """打印调试信息"""
    prefix = f"[{level}]"
    print(f"{prefix} {msg}")

def print_node(node, label=""):
    """打印9宫格节点"""
    fmt = "\n".join([f"{node[i]:2d} {node[i+1]:2d} {node[i+2]:2d}" 
                     for i in range(0, 9, 3)])
    print(f"{label}\n{fmt}\n")

def out(list):
    """输出搜索路径"""
    for j in range(len(list)):
        if j % 3 == 0:
            print('\t')
        print(list[j], end=' ')
    print('\t')

# ==================== 算法实现函数 ====================

def move(direction, index):
    """修改空格的索引，方便接下来不同状态之间的交换"""
    if direction == 'up':
        return index - 3
    if direction == 'down':
        return index + 3
    if direction == 'left':
        return index - 1
    if direction == 'right':
        return index + 1

def issolution(array):
    """判断8数码逆序的奇偶性"""
    num = 0
    for i in range(len(array) - 1):
        for j in range(i + 1, len(array)):
            if array[i] == 0 or array[j] == 0:
                continue
            if array[i] < array[j]:
                num += 1
    return num % 2

def hx(current, goal):
    """A*算法的估计函数 - 计算与目标相同位置的个数"""
    count = 0
    for i in range(len(current)):
        if current[i] == goal[i]:
            count += 1
    return count

def manhattan_distance(current, goal):
    """曼哈顿距离 - 更好的启发函数"""
    distance = 0
    for i in range(9):
        if current[i] != 0:
            # 计算当前位置到目标位置的曼哈顿距离
            current_row, current_col = i // 3, i % 3
            target_row, target_col = 0, 0
            for j in range(9):
                if goal[j] == current[i]:
                    target_row, target_col = j // 3, j % 3
                    break
            distance += abs(current_row - target_row) + abs(current_col - target_col)
    return distance

# ==================== 三种搜索算法的统一框架 ====================

class SearchAlgorithm:
    def __init__(self, start, goal, algorithm_type):
        self.start = start
        self.goal = goal
        self.algorithm_type = algorithm_type  # 'BFS', 'DFS', 'ASTAR'
        
        self.open = []
        self.close = []
        self.creatp = 0      # 创建的节点数
        self.serchp = 0      # 搜索的节点数
        self.start_time = 0
        self.end_time = 0
        
    def path(self, array1, array2):
        """生成新的结点并记录搜索路径"""
        p = array1[:]
        p.insert(0, array2)
        
        # 判断扩展的节点是否已经处理过
        for i in self.close:
            if i[0] == p[0]:
                return False
        
        # 根据算法类型添加到open表
        if self.algorithm_type == 'BFS':
            self.open.append(p)  # 广度优先：从队列尾部添加
        elif self.algorithm_type == 'DFS':
            self.open.insert(0, p)  # 深度优先：从队列头部添加
        elif self.algorithm_type == 'ASTAR':
            self.open.append(p)  # 先添加，后排序
        
        return True
    
    def arrangeopen(self):
        """A*算法的重排open表"""
        if self.algorithm_type != 'ASTAR':
            return
        
        # 使用曼哈顿距离排序（更高效）
        for i in range(len(self.open) - 1):
            for j in range(i + 1, len(self.open)):
                h_i = manhattan_distance(self.open[i][0], self.goal)
                h_j = manhattan_distance(self.open[j][0], self.goal)
                if h_i > h_j:
                    self.open[i], self.open[j] = self.open[j], self.open[i]
    
    def expandnode(self, this):
        """上、下、左、右扩展结点"""
        zero_index = this[0].index(0)
        
        # 上
        if zero_index > 2:
            node = this[0].copy()
            a = zero_index
            b = move('up', a)
            node[a], node[b] = node[b], node[a]
            self.path(this, node)
            self.creatp += 1
        
        # 下
        if zero_index < 6:
            node = this[0].copy()
            a = zero_index
            b = move('down', a)
            node[a], node[b] = node[b], node[a]
            self.path(this, node)
            self.creatp += 1
        
        # 左
        if zero_index != 0 and zero_index != 3 and zero_index != 6:
            node = this[0].copy()
            a = zero_index
            b = move('left', a)
            node[a], node[b] = node[b], node[a]
            self.path(this, node)
            self.creatp += 1
        
        # 右
        if zero_index != 2 and zero_index != 5 and zero_index != 8:
            node = this[0].copy()
            a = zero_index
            b = move('right', a)
            node[a], node[b] = node[b], node[a]
            self.path(this, node)
            self.creatp += 1
    
    def search(self, max_depth=362880, show_path=True):
        """执行搜索算法"""
        self.start_time = time.time()
        
        # 初始化
        self.open = []
        self.close = []
        self.creatp = 0
        self.serchp = 0
        
        self.open.append([self.start])
        
        print(f"\n{'='*60}")
        print(f"【{self.algorithm_type}算法】- 调试运行")
        print(f"初始状态: {self.start}")
        print(f"目标状态: {self.goal}")
        print(f"{'='*60}\n")
        
        while True:
            # 初始状态即为解
            if self.start == self.goal:
                print('初始状态即为解!')
                break
            
            # open表为空，未找到解
            if len(self.open) == 0:
                debug_print("Open表为空，未找到解", "WARNING")
                self.end_time = time.time()
                return False
            
            # 搜索深度过大，停止
            if len(self.close) > max_depth:
                debug_print(f"搜索深度超过限制({max_depth})，停止", "WARNING")
                self.end_time = time.time()
                return False
            
            # 每100步打印一次调试信息
            if self.serchp % 100 == 0:
                debug_print(f"步骤#{self.serchp}: Open表={len(self.open)}, Close表={len(self.close)}, 创建节点数={self.creatp}")
            
            # 取出open表的第一个节点
            this = self.open.pop(0)
            self.serchp += 1
            self.close.append(this)
            
            # 检查是否为目标节点
            if this[0] == self.goal:
                print('\n搜索成功!')
                self.end_time = time.time()
                
                # 输出统计信息
                self.print_statistics(this)
                
                # 输出搜索路径
                if show_path and len(this) <= 50:  # 路径过长时不输出
                    print("\n【搜索路径】(初始 -> 目标):")
                    print("="*60)
                    for idx, state in enumerate(this[::-1]):
                        print(f"步骤 {idx}:")
                        print_node(state, "")
                elif show_path:
                    print(f"\n【搜索路径过长】(需要 {len(this)-1} 步)")
                
                return True
            
            # 扩展节点
            self.expandnode(this)
            
            # A*算法排序open表
            if self.algorithm_type == 'ASTAR':
                self.arrangeopen()
    
    def print_statistics(self, solution_path):
        """打印统计信息"""
        elapsed_time = self.end_time - self.start_time
        
        print("\n【搜索统计】:")
        print(f"  算法类型: {self.algorithm_type}")
        print(f"  创建节点数: {self.creatp}")
        print(f"  搜索节点数: {self.serchp}")
        print(f"  解路径长度: {len(solution_path) - 1} 步")
        print(f"  Open表最终大小: {len(self.open)}")
        print(f"  Close表最终大小: {len(self.close)}")
        print(f"  执行耗时: {elapsed_time:.4f} 秒")
        print(f"  搜索效率(路径步数/搜索节点): {(len(solution_path)-1)/self.serchp:.4f}")


# ==================== 主程序 ====================

if __name__ == "__main__":
    # 测试用例
    start = [2, 8, 3, 1, 6, 4, 7, 0, 5]
    goal = [1, 2, 3, 8, 0, 4, 7, 6, 5]
    
    # 检查可解性
    if issolution(start) != issolution(goal):
        print('该始末状态的8数码无解')
        exit()
    
    # 存储结果用于对比
    results = {}
    
    # ========== 算法1: BFS（广度优先搜索） ==========
    print("\n\n" + "█"*60)
    print("█ 【第一轮】BFS - 广度优先搜索")
    print("█"*60)
    bfs = SearchAlgorithm(start, goal, 'BFS')
    results['BFS'] = bfs.search(show_path=False)
    
    # ========== 算法2: DFS（深度优先搜索） ==========
    print("\n\n" + "█"*60)
    print("█ 【第二轮】DFS - 深度优先搜索")
    print("█"*60)
    dfs = SearchAlgorithm(start, goal, 'DFS')
    results['DFS'] = dfs.search(max_depth=50, show_path=False)  # 限制深度避免过长搜索
    
    # ========== 算法3: A*搜索 ==========
    print("\n\n" + "█"*60)
    print("█ 【第三轮】A* - A*搜索算法")
    print("█"*60)
    astar = SearchAlgorithm(start, goal, 'ASTAR')
    results['ASTAR'] = astar.search(show_path=True)
    
    # ========== 对比分析 ==========
    print("\n\n" + "█"*60)
    print("█ 【算法对比分析】")
    print("█"*60)
    
    print("\n┌─ 性能对比 ─────────────────────────────────────┐")
    print("│")
    print(f"│ 算法      │ 创建节点 │ 搜索节点 │ 路径长度 │ 耗时(秒)")
    print("│" + "─"*53)
    
    for alg_name in ['BFS', 'DFS', 'ASTAR']:
        if alg_name == 'BFS':
            alg = bfs
        elif alg_name == 'DFS':
            alg = dfs
        else:
            alg = astar
        
        elapsed = alg.end_time - alg.start_time
        print(f"│ {alg_name:6s}    │ {alg.creatp:8d} │ {alg.serchp:8d} │ {len(alg.close):8d} │ {elapsed:8.4f}")
    
    print("│")
    print("└─────────────────────────────────────────────────┘")
    
    # 效率分析
    print("\n┌─ 效率对比（搜索节点数） ───────────────────────────┐")
    print("│")
    
    min_search = min(bfs.serchp, dfs.serchp, astar.serchp)
    
    print(f"│ BFS:   {bfs.serchp:6d} 节点  ({bfs.serchp/min_search:.1f}x)")
    print(f"│ DFS:   {dfs.serchp:6d} 节点  ({dfs.serchp/min_search:.1f}x)")
    print(f"│ A*:    {astar.serchp:6d} 节点  ({astar.serchp/min_search:.1f}x)  《最优》")
    print("│")
    print("└────────────────────────────────────────────────┘")
    
    print("\n【总结】")
    print("  • BFS: 广度优先，保证最短路径，但搜索节点最多")
    print("  • DFS: 深度优先，可能陷入死递归，搜索效率最差")
    print("  • A*:  使用启发函数，搜索节点最少，效率最高")

