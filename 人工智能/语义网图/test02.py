import networkx as nx 
import matplotlib.pyplot as plt 

# 1. 定义语义网络数据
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

# 2. 构建并可视化图（保持原逻辑并优化显示）
def visualize_network(network):
    G = nx.DiGraph()
    for node, relations in network.items():
        G.add_node(node)
        for rel, target in relations.items():
            if isinstance(target, list):
                for t in target: G.add_edge(node, t, label=rel)
            else:
                G.add_edge(node, target, label=rel)

    plt.figure(figsize=(10, 7))
    plt.rcParams['font.sans-serif'] = ['SimHei'] 
    pos = nx.spring_layout(G, k=1.5, seed=42)
    
    nx.draw_networkx_nodes(G, pos, node_size=1500, node_color="lightblue")
    nx.draw_networkx_edges(G, pos, edge_color="gray", arrowsize=20, connectionstyle='arc3,rad=0.1')
    nx.draw_networkx_labels(G, pos, font_size=10)
    
    edge_labels = nx.get_edge_attributes(G, "label")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=9)
    
    plt.title("动物分类语义网络图")
    plt.axis("off")
    plt.show()

# 3. 修改后的推理逻辑：支持属性继承
def infer_all_properties(node, network, visited=None):
    """
    递归推理：获取一个节点自身及其通过 is-a 继承的所有属性
    """
    if visited is None:
        visited = set()
    
    if node not in network or node in visited:
        return set(), []

    visited.add(node)
    all_props = set()
    reasoning_chain = [] # 用于记录推理路径

    node_data = network[node]

    # 1. 获取当前节点直接定义的属性
    if "has-property" in node_data:
        props = node_data["has-property"]
        props_list = props if isinstance(props, list) else [props]
        for p in props_list:
            all_props.add(p)
            reasoning_chain.append(f"{node} 拥有属性: {p}")

    # 2. 通过 is-a 关系向上继承属性
    if "is-a" in node_data:
        parent = node_data["is-a"]
        reasoning_chain.append(f"{node} 是 {parent} 的一种 (is-a)")
        
        # 递归调用父节点
        parent_props, parent_chain = infer_all_properties(parent, network, visited)
        all_props.update(parent_props)
        reasoning_chain.extend(parent_chain)

    return all_props, reasoning_chain

# --- 主程序运行 ---
if __name__ == '__main__':
    # A. 可视化
    visualize_network(semantic_network)

    # B. 推理测试：猫具有哪些属性？
    test_node = "猫"
    print(f"--- 正在对【{test_node}】进行语义推理 ---")
    
    properties, steps = infer_all_properties(test_node, semantic_network)
    
    print("\n推理过程：")
    for step in steps:
        print(f"  > {step}")
        
    print(f"\n最终结论：")
    print(f"【{test_node}】具有的所有属性为: {list(properties)}")

    # 补充测试：鸟类
    print(f"\n--- 正在对【鸽子】进行语义推理 ---")
    p2, s2 = infer_all_properties("鸽子", semantic_network)
    print(f"【鸽子】具有的所有属性为: {list(p2)}")