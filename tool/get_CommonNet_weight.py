



import numpy as np
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt


def get_Graph(matrix,node_names):

    G = nx.Graph()
    print('def get_Grapg',len(node_names))
    for i, name in enumerate(node_names):
        G.add_node(name)
    print('def get_Grapg',len(G.nodes()))
    for i in range(len(matrix)):
        for j in range(i + 1, len(matrix[i])):
            if matrix[i][j] == 1:
                G.add_edge(node_names[i], node_names[j],weight = matrix[i][j])


    return G




def get_CommonNet_weight(matrix1,matrix2,nodes1,nodes2):
    '''

    :param matrix1:  带权重的矩阵
    :param matrix2:
    :return: 保留两个网络原有的相关性
    '''

    G1 = nx.from_numpy_array(matrix1)  # 包含权重的图
    G2 = nx.from_numpy_array(matrix2)


    # 创建数字节点到名称的映射
    node_name_mapping1 = {i: name for i, name in zip(G1.nodes(), nodes1)}
    G1 = nx.relabel_nodes(G1, node_name_mapping1)

    node_name_mapping2 = {i: name for i, name in zip(G2.nodes(), nodes2)}
    G2 = nx.relabel_nodes(G2, node_name_mapping2)


    for nn in range(len(G1.nodes())):
        if list(G1.nodes())[nn] != list(G2.nodes())[nn]:
            print(list(G1.nodes())[nn],'#',list(G2.nodes())[nn])

    # 计算两个图的节点和交集
    common_nodes = set(G1.nodes()).intersection(G2.nodes())

    edges1_to_keep = [i for i in G1.edges() if i[0] in common_nodes and i[1] in common_nodes]
    edges2_to_keep = [j for j in G2.edges() if j[0] in common_nodes and j[1] in common_nodes]

    weight_edges1_to_keep = [(e[0],e[1],G1.get_edge_data(e[0],e[1])['weight']) for e in edges1_to_keep]
    weight_edges2_to_keep = [(e[0], e[1], G2.get_edge_data(e[0], e[1])['weight']) for e in edges2_to_keep]


    # print('node_name_mapping1',node_name_mapping1)
    # print('node_name_mapping1',node_name_mapping2)

    filtered_G1 = nx.Graph()
    filtered_G1.add_nodes_from(common_nodes)
    filtered_G1.add_weighted_edges_from(weight_edges1_to_keep)


    filtered_G2 = nx.Graph()
    filtered_G2.add_nodes_from(common_nodes)
    filtered_G2.add_weighted_edges_from(weight_edges2_to_keep)

    return filtered_G1,filtered_G2

# 通过测试
# M1 = np.array([[0,1,8,2,0,5],[1,0,0,0,3,0],[8,0,0,4,7,0],[2,0,4,0,0,0],[0,3,7,0,0,6],[5,0,0,0,6,0]])
# M2 = np.array([[0,0,0,8,9],[0,0,0,4,10],[0,0,0,7,0],[8,4,7,0,0],[9,10,0,0,0]])
# nodes1 = ['a','b','c','d','e','f']
# nodes2 = ['a','b','c','d','e']
#
#
#
#
# a,b = get_CommonNet(M1,M2,nodes1,nodes2)
# nx.draw_networkx(a,with_labels=True)
# plt.show()
# print(a.nodes())
# print(a.edges(data = True))
# print(b.nodes())
# print(b.edges(data = True))# 输出的边应该是不一样的

# print(list(a.neighbors(2))) # 查找邻居节点

# degrees = dict(a.degree())  # 查找最大度
# max_degree_node = max(degrees, key=degrees.get)
# max_degree = degrees[max_degree_node]
# print(max_degree)


# 介数
# betweenness = nx.betweenness_centrality(a)
# print(betweenness.values())
# print(betweenness.keys())
# print(betweenness.get(4))
# print(betweenness.items())
#
# for node, betweenness_value in betweenness.items():
#     print(f"节点 {node} 的介数为 {betweenness_value}")