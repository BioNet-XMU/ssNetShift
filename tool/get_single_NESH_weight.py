
import pandas as pd
import numpy as np
import networkx as nx
import seaborn as sns
import matplotlib.pyplot as plt

m = 0.0163
s = 2.442

def get_single_NESH_weight(filtered_G1,filtered_G2,thr,G1_n):

    '''

    :param filtered_G1:
    :param filtered_G2:
    :param thr: z score 阈值
    :return:
    '''

    G1_matrix = nx.to_numpy_array(filtered_G1)  # 权重 矩阵
    G2_matrix = nx.to_numpy_array(filtered_G2)

    # 将矩阵变为-1 0 1的二值矩阵

    # Bi_G1_matrix = np.where(G1_matrix > thr, 1, np.where(G1_matrix < -thr, -1, 0))
    # 计算矩阵 A 中按绝对值排序的第 n 大值作为阈值
    threshold = np.partition(np.abs(G1_matrix).flatten(), -G1_n)[-G1_n]

    # 创建一个新的矩阵，将绝对值大于或等于阈值的元素置为 1，其余置为 0
    Bi_G1_matrix = np.where(G1_matrix >= threshold, 1, np.where(G1_matrix <= -threshold, -1, 0))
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
    Subtrlist = []

    metalist_weight = []
    for j in range(Bi_G1_matrix.shape[1]):
        metalist_weight.append(nodelist2[j])
        N1 = Bi_G1_matrix[:, j]
        N2 = Bi_G2_matrix[:, j]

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

    return NESHlist, Xlist, Ylist, Zlist, Inlist, Unlist, Subtrlist, metalist_weight

