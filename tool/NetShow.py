

import networkx as nx
import matplotlib.pyplot as plt
import numpy as np


def NetShow(G,nodecolorlist,pos,t,saveload):

    # show


    # 绘制图形
    plt.figure(figsize=(12, 12))
    nx.draw_networkx_edges(G, pos, alpha=0.03, edge_color='cornflowerblue')

    # 绘制节点
    nx.draw_networkx_nodes(G, pos, node_size=80, node_color=nodecolorlist, edgecolors='grey')

    # 设置图形的标题和去除坐标轴
    plt.title(t)
    plt.axis('off')
    plt.savefig(saveload, format='jpg')
    # 显示图形
    plt.show()

    return