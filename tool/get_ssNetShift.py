
import pandas as pd
import numpy as np

from sklearn.metrics import jaccard_score
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.metrics import pairwise_distances
from scipy.spatial.distance import euclidean
from get_CommonNet_weight import get_CommonNet_weight
from get_CommonNet import get_CommonNet
from get_NESH_weight import get_NESH_weight
from get_CorrNet import get_CorrNet
from get_NESH import get_NESH
from get_Betweenness import get_Betweenness
import seaborn as sns
from scipy.cluster.hierarchy import fcluster,linkage
from get_single_NESH_weight import get_single_NESH_weight
import networkx as nx
from community import community_louvain
from collections import defaultdict
from networkx.algorithms.community import louvain_communities
from matplotlib.cm import ScalarMappable
from sklearn.preprocessing import StandardScaler

# 确保显示负号
plt.rcParams['axes.unicode_minus'] = True



def data_scaler(df):
    '''

    :param df: 行是样本，列是
    :return:
    '''

    i = list(df.index)
    c = list(df.columns)

    scaler_n = StandardScaler()  # 标准化
    matrix = scaler_n.fit_transform(df)  # 标准化

    mpd = pd.DataFrame(matrix)
    mpd.index = i
    mpd.columns = c

    return mpd





def edges_updata(G,zthr):

    '''

    :param G:
    :param zthr: 设置的阈值
    :return:
    '''

    # 更新边的权重
    edges_to_remove = []
    for u, v, data in G.edges(data=True):
        weight = data['weight']
        if weight > zthr:
            G[u][v]['weight'] = 1
        elif weight < -zthr:
            G[u][v]['weight'] = -1
        else:
        #     # 将权重设置为0的边去掉
            edges_to_remove.append((u, v))
    G.remove_edges_from(edges_to_remove)
    return G

def edge_rank_update(G,G1_n):
    '''

    :param G:
    :param G1_n: 取绝对值排名靠前的前G1_n条边
    :return:
    '''

    # 获取所有边及其权重
    edges = list(G.edges(data=True))

    # 获取所有边的权重并排序，找到前 n 大的权重作为阈值
    weights = [abs(data['weight']) for _, _, data in edges]
    threshold = np.partition(weights, -G1_n)[-G1_n]

    # 创建一个新图，保留前 n 大绝对值的边，将其权重置为 1
    new_G = nx.Graph()
    new_G.add_nodes_from(list(G.nodes()))
    for u, v, data in edges:
        if data['weight'] >= threshold:

            new_G.add_edge(u, v, weight = 1)
        elif data['weight'] < -threshold:
            new_G.add_edge(u, v, weight = -1)

    return new_G






def get_single_NetShfit(N_corrpd,P_corrpd,zthr,G1_n):
    '''

    :param N_corrpd: 健康  行是代谢物  列是样本
    :param P_corrpd:
    :return:
    '''

    ControlNet = get_CorrNet(N_corrpd.values,0)  # 全连接图
    CaseNet = get_CorrNet(P_corrpd.values, 0)



    meta_label = list(N_corrpd.columns)


    # 2. CommonNet
    filtered_ControlNet_w, filtered_CaseNet_w = get_CommonNet_weight(ControlNet, CaseNet, meta_label, meta_label)
    filtered_ControlNet, filtered_CaseNet = get_CommonNet(ControlNet, CaseNet, meta_label, meta_label)
    c1, c2 = get_CommonNet_weight(ControlNet, CaseNet, meta_label, meta_label)

    # 3.NESH
    NESHlist_weight, X_weight, Y_weight, Z_weight, Inlist_weight, Unlist_weight, Subtrlist_weight, metalist_weight = get_single_NESH_weight(
        filtered_ControlNet_w, filtered_CaseNet_w, zthr,G1_n)
    # NESHlist, X, Y, Z, Inlist, Unlist, Subtrlist, metalist = get_NESH(filtered_ControlNet, filtered_CaseNet)


    # 全连接图计算的Betweens为0
    # 4. Betweenness

    # 将矩阵变为-1 0 1的二值矩阵

    # N_corrpd_transformed = N_corrpd.applymap(lambda x: 1 if x > zthr else (-1 if x < -zthr else 0))
    # P_corrpd_transformed = P_corrpd.applymap(lambda x: 1 if x > zthr else (-1 if x < -zthr else 0))
    #
    # f_Control_w = nx.from_pandas_adjacency(N_corrpd_transformed)
    # f_Case_w = nx.from_pandas_adjacency(P_corrpd_transformed)

    f1 = edge_rank_update(c1,G1_n)
    f2 = edges_updata(c2,zthr)
    print(len(f2.edges()))
    DeltaBlist, delt_metalist = get_Betweenness(f1, f2)

    return NESHlist_weight,DeltaBlist, metalist_weight, delt_metalist