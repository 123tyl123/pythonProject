# --- 以下为你提供代码的调试运行版本 ---
import networkx as nx
import matplotlib.pyplot as plt

# 1. 解决中文乱码问题 (Windows系统常用SimHei)
plt.rcParams['font.sans-serif'] = ['SimHei'] 
plt.rcParams['axes.unicode_minus'] = False 

semantic_network = {
    "猫": {"is-a": "哺乳动物"},
    "狗": {"is-a": "哺乳动物"},
    "鸽子": {"is-a": "鸟类"},
    "哺乳动物": {"is-a": "动物", "has-property": ["胎生", "有毛"]},
    "鸟类": {"is-a": "动物", "has-property": ["卵生", "有毛", "会飞"]},
    "动物": {},
    "胎生": {},
    "卵生": {},
    "有毛": {},
    "会飞": {}
}

# 2. 构建图并可视化
def debug_visualize():
    G = nx.DiGraph()
    for node1, relations in semantic_network.items():
        for rel, node2_list in relations.items():
            if isinstance(node2_list, list):
                for node2 in node2_list:
                    G.add_edge(node1, node2, label=rel)
            else:
                G.add_edge(node1, node2_list, label=rel)
    
    plt.figure(figsize=(10, 6))
    pos = nx.spring_layout(G, k=1.0) # k值调小一点让节点分布更紧凑
    nx.draw_networkx_nodes(G, pos, node_size=1000, node_color="skyblue")
    nx.draw_networkx_edges(G, pos, arrowsize=15)
    nx.draw_networkx_labels(G, pos, font_size=10)
    edge_labels = nx.get_edge_attributes(G, "label")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    plt.title("语义网络可视化调试")
    plt.axis("off")
    plt.show()

# 3. 原始推理函数调试
def semantic_reasoning(start_node, target_relation, semantic_network):
    visited = set()
    path = []
    result = []

    def dfs(current_node):
        visited.add(current_node)
        path.append(current_node)
        if current_node in semantic_network:
            # 这里的逻辑：只查找当前指定的 target_relation
            for rel, next_nodes in semantic_network[current_node].items():
                if rel == target_relation:
                    next_nodes_list = next_nodes if isinstance(next_nodes, list) else [next_nodes]
                    for next_node in next_nodes_list:
                        if next_node not in visited:
                            dfs(next_node)
        if len(path) >= 2:
            result.append(" → ".join(path))
        path.pop()
        visited.remove(current_node)

    dfs(start_node)
    return result

if __name__ == '__main__':
    # 调试一：可视化是否正常弹出？
    print("正在启动可视化界面...")
    # debug_visualize() # 如果在服务器运行请注释掉这一行

    # 调试二：路径推理结果验证
    # 测试 1: 查找 哺乳动物 的属性
    start_node = "哺乳动物"
    target_rel = "has-property"
    res1 = semantic_reasoning(start_node, target_rel, semantic_network)
    print(f"\n调试结果1 ({start_node} 的 {target_rel} 路径):")
    for r in res1: print(f"  {r}")

    # 测试 2: 查找 猫 的分类路径
    start_node2 = "猫"
    target_rel2 = "is-a"
    res2 = semantic_reasoning(start_node2, target_rel2, semantic_network)
    print(f"\n调试结果2 ({start_node2} 的 {target_rel2} 路径):")
    for r in res2: print(f"  {r}")