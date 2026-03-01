

import numpy as np
import pandas as pd
import networkx as nx
import seaborn as sns
import matplotlib.pyplot as plt

def get_NESH_weight(filtered_G1,filtered_G2,thr):

    '''

    :param filtered_G1:两个图的节点是一样的
    :param filtered_G2:
    :return:
    '''

    G1_matrix = nx.to_numpy_array(filtered_G1)  # 权重 矩阵
    G2_matrix = nx.to_numpy_array(filtered_G2)

    # 将矩阵变为-1 0 1的二值矩阵
    Bi_G1_matrix = np.where(G1_matrix > thr, 1, np.where(G1_matrix < -thr, -1, 0))
    Bi_G2_matrix = np.where(G2_matrix > thr, 1, np.where(G2_matrix < -thr, -1, 0))

    nodelist1 = list(filtered_G1.nodes())
    nodelist2 = list(filtered_G2.nodes())

    # 遍历每一个节点,观察其邻居节点的情况
    NESHlist = []
    Xlist = []
    Ylist = []
    Zlist = []
    Inlist = []
    Unlist = []
    Subtrlist= []

    metalist_weight = []
    for j in range(Bi_G1_matrix.shape[1]):
        metalist_weight.append(nodelist2[j])
        N1 = Bi_G1_matrix[:,j]
        N2 = Bi_G2_matrix[:,j]

        N1_in_N2 = np.sum((N1 == N2) & (N1 != 0))
        N1_un_N2 = np.sum((N1 != 0) | (N2 != 0))

        if N1_un_N2 != 0:

            X = N1_in_N2 / N1_un_N2

            # N2_subt_N1 = np.sum(N1 != N2)  #
            N2_subt_N1 = sum(1 for x, y in zip(N1, N2) if y != 0 and x != y)
            degrees = dict(filtered_G2.degree())

            max_degree_node = max(degrees, key=degrees.get)

            max_degree = degrees[max_degree_node]
            Y = N2_subt_N1 / max_degree

            Z = N2_subt_N1 / N1_un_N2

            nesh = 1 - (X - (Y + Z))
            NESHlist.append(nesh)

            Xlist.append(X)
            Ylist.append(Y)
            Zlist.append(Z)
            Inlist.append(N1_in_N2)
            Unlist.append(N1_un_N2)
            Subtrlist.append(N2_subt_N1)

        elif N1_un_N2 == 0:

            NESHlist.append('null')

            Xlist.append('null')
            Ylist.append('null')
            Zlist.append('null')
            Inlist.append('null')
            Unlist.append('null')
            Subtrlist.append('null')

    return NESHlist,Xlist,Ylist,Zlist,Inlist,Unlist,Subtrlist,metalist_weight