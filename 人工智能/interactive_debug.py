"""
交互式算法调试和对比工具
支持：1. 单个算法详细调试
      2. 三种算法性能对比
      3. 不同测试用例分析
      4. 详细的搜索过程追踪
"""

import time
from debug_three_algorithms import SearchAlgorithm, issolution

# ==================== 测试用例库 ====================

TEST_CASES = {
    "简单": {
        "start": [2, 8, 3, 1, 6, 4, 7, 0, 5],
        "goal": [1, 2, 3, 8, 0, 4, 7, 6, 5],
        "description": "中等复杂度，5步可达"
    },
    "极简": {
        "start": [1, 2, 3, 0, 8, 4, 7, 6, 5],
        "goal": [1, 2, 3, 8, 0, 4, 7, 6, 5],
        "description": "仅需1步"
    },
    "困难": {
        "start": [8, 7, 6, 5, 4, 3, 2, 1, 0],
        "goal": [1, 2, 3, 8, 0, 4, 7, 6, 5],
        "description": "很深的解，需要多步"
    },
    "无解": {
        "start": [2, 8, 3, 1, 0, 4, 7, 5, 6],
        "goal": [1, 2, 3, 8, 0, 4, 7, 6, 5],
        "description": "逆序奇偶性不同，无解"
    }
}

# ==================== 详细调试函数 ====================

def detailed_debug(algorithm_name, start, goal):
    """详细调试单一算法"""
    print(f"\n{'='*70}")
    print(f"【{algorithm_name}算法 - 详细调试】")
    print(f"{'='*70}")
    print(f"初始状态: {start}")
    print(f"目标状态: {goal}")
    
    # 检查可解性
    if issolution(start) != issolution(goal):
        print("\n❌ 警告: 该问题无解（逆序奇偶性不同）")
        return
    
    searcher = SearchAlgorithm(start, goal, algorithm_name)
    
    # 修改搜索以获取详细信息
    start_time = time.time()
    
    # 手动执行搜索并输出详细步骤
    searcher.open = []
    searcher.close = []
    searcher.creatp = 0
    searcher.serchp = 0
    searcher.open.append([start])
    
    step_log = []
    
    while True:
        if start == goal:
            print('初始状态即为解!')
            break
        
        if len(searcher.open) == 0:
            print('未找到解')
            break
        
        this = searcher.open.pop(0)
        searcher.serchp += 1
        searcher.close.append(this)
        
        # 记录状态
        step_log.append({
            'step': searcher.serchp,
            'open_size': len(searcher.open),
            'close_size': len(searcher.close),
            'created': searcher.creatp,
            'current_state': this[0].copy(),
            'depth': len(this) - 1
        })
        
        if this[0] == goal:
            elapsed = time.time() - start_time
            print(f'\n✅ 搜索成功!')
            print(f"总步数: {searcher.serchp}")
            print(f"总创建节点: {searcher.creatp}")
            print(f"路径长度: {len(this)-1}")
            print(f"耗时: {elapsed:.6f} 秒")
            
            # 输出关键步骤
            print(f"\n【关键步骤记录】")
            for i, log in enumerate(step_log):
                if i % 5 == 0 or i == len(step_log) - 1:
                    print(f"步骤#{log['step']}: Open={log['open_size']:4d}, "
                          f"Close={log['close_size']:4d}, 深度={log['depth']:2d}")
            
            return True
        
        if len(searcher.close) > 500:  # 防止过长搜索
            elapsed = time.time() - start_time
            print(f'\n⚠️ 搜索超过500步，已停止')
            print(f"已搜索节点: {searcher.serchp}")
            print(f"耗时: {elapsed:.6f} 秒")
            return False
        
        searcher.expandnode(this)
        
        if algorithm_name == 'ASTAR':
            searcher.arrangeopen()
    
    return False

# ==================== 对比分析函数 ====================

def comparison_analysis(start, goal):
    """三种算法性能对比"""
    print(f"\n{'='*70}")
    print(f"【三种算法 - 性能对比】")
    print(f"{'='*70}")
    print(f"初始状态: {start}")
    print(f"目标状态: {goal}\n")
    
    # 检查可解性
    if issolution(start) != issolution(goal):
        print("❌ 该问题无解！")
        return
    
    results = {}
    algorithms = ['BFS', 'DFS', 'ASTAR']
    
    for alg in algorithms:
        searcher = SearchAlgorithm(start, goal, alg)
        success = searcher.search(max_depth=500, show_path=False)
        results[alg] = {
            'success': success,
            'searcher': searcher
        }
    
    # 生成对比表格
    print(f"\n{'─'*70}")
    print(f"│ 算法  │ 创建 │ 搜索 │ 路径 │ 耗时(ms) │ 状态│")
    print(f"│{'─'*65}│")
    
    for alg in algorithms:
        r = results[alg]['searcher']
        elapsed = (r.end_time - r.start_time) * 1000
        status = "✅成功" if results[alg]['success'] else "⚠️失败"
        print(f"│ {alg:4s} │ {r.creatp:4d} │ {r.serchp:4d} │ {len(r.close):4d} │ "
              f"{elapsed:8.2f} │{status:4s}│")
    
    print(f"└{'─'*65}┘")

# ==================== 用户交互界面 ====================

def interactive_menu():
    """交互式菜单"""
    while True:
        print("\n" + "="*70)
        print("【 8数码搜索算法调试工具 】")
        print("="*70)
        print("1. 快速对比（按测试用例）")
        print("2. 详细调试单个算法")
        print("3. 自定义输入调试")
        print("4. 性能基准测试")
        print("5. 退出")
        print("="*70)
        
        choice = input("请选择 (1-5): ").strip()
        
        if choice == '1':
            quick_comparison()
        elif choice == '2':
            debug_single_algorithm()
        elif choice == '3':
            custom_debug()
        elif choice == '4':
            benchmark_test()
        elif choice == '5':
            print("再见！")
            break
        else:
            print("❌ 无效选择！")

def quick_comparison():
    """快速对比"""
    print("\n【选择测试用例】")
    cases = list(TEST_CASES.keys())
    for i, case in enumerate(cases, 1):
        print(f"{i}. {case}: {TEST_CASES[case]['description']}")
    
    choice = input("请选择 (1-4): ").strip()
    try:
        case_name = cases[int(choice) - 1]
        case = TEST_CASES[case_name]
        print(f"\n┌─ 选择的用例: {case_name}")
        print(f"└─ {case['description']}\n")
        comparison_analysis(case['start'], case['goal'])
    except (ValueError, IndexError):
        print("❌ 无效选择！")

def debug_single_algorithm():
    """调试单一算法"""
    print("\n【选择算法】")
    print("1. BFS (广度优先)")
    print("2. DFS (深度优先)")
    print("3. A* (A*搜索)")
    
    alg_choice = input("请选择 (1-3): ").strip()
    alg_map = {'1': 'BFS', '2': 'DFS', '3': 'ASTAR'}
    
    if alg_choice not in alg_map:
        print("❌ 无效选择！")
        return
    
    print("\n【选择测试用例】")
    cases = list(TEST_CASES.keys())
    for i, case in enumerate(cases, 1):
        print(f"{i}. {case}")
    
    case_choice = input("请选择 (1-4): ").strip()
    try:
        case_name = cases[int(case_choice) - 1]
        case = TEST_CASES[case_name]
        detailed_debug(alg_map[alg_choice], case['start'], case['goal'])
    except (ValueError, IndexError):
        print("❌ 无效选择！")

def custom_debug():
    """自定义输入"""
    print("\n【自定义状态】")
    print("输入9个数字 (0-8)，用空格分隔")
    
    try:
        start_str = input("初始状态: ").strip()
        goal_str = input("目标状态: ").strip()
        
        start = [int(x) for x in start_str.split()]
        goal = [int(x) for x in goal_str.split()]
        
        if len(start) != 9 or len(goal) != 9:
            print("❌ 必须精确输入9个数字！")
            return
        
        if set(start) != set(range(9)) or set(goal) != set(range(9)):
            print("❌ 必须包含0-8的所有数字！")
            return
        
        print("\n【选择算法】")
        print("1. BFS  2. DFS  3. A*  4. 全部对比")
        alg_choice = input("请选择: ").strip()
        
        if alg_choice in ['1', '2', '3']:
            alg_map = {'1': 'BFS', '2': 'DFS', '3': 'ASTAR'}
            detailed_debug(alg_map[alg_choice], start, goal)
        elif alg_choice == '4':
            comparison_analysis(start, goal)
        else:
            print("❌ 无效选择！")
    
    except ValueError:
        print("❌ 输入格式错误！")

def benchmark_test():
    """基准测试"""
    print("\n【基准测试】")
    print("对所有测试用例进行性能测试...\n")
    
    for case_name, case in TEST_CASES.items():
        print(f"\n{'='*70}")
        print(f"测试用例: {case_name}")
        print(f"{'='*70}")
        comparison_analysis(case['start'], case['goal'])

# ==================== 主程序 ====================

if __name__ == "__main__":
    print("\n")
    print("██████████████████████████████████████████████████████████████████")
    print("█                                                                  █")
    print("█   8数码搜索问题 - 交互式算法调试和对比工具                       █")
    print("█                                                                  █")
    print("█   支持功能:                                                      █")
    print("█   • BFS (广度优先搜索)                                           █")
    print("█   • DFS (深度优先搜索)                                           █")
    print("█   • A*  (A*搜索算法)                                             █")
    print("█                                                                  █")
    print("██████████████████████████████████████████████████████████████████\n")
    
    interactive_menu()
