import pandas as pd
import numpy as np
from get_CommonNet_weight import get_CommonNet_weight
from get_CorrNet import get_CorrNet
from get_Betweenness import get_Betweenness
from get_single_NESH_weight import get_single_NESH_weight
import networkx as nx

def edges_updata(G,zthr):
    '''
    :param G:
    :param zthr:  the threshold
    :return:
    '''

    # Update edge weights
    edges_to_remove = []
    for u, v, data in G.edges(data=True):
        weight = data['weight']
        if weight > zthr:
            G[u][v]['weight'] = 1
        elif weight < -zthr:
            G[u][v]['weight'] = -1
        else:
            edges_to_remove.append((u, v))
    G.remove_edges_from(edges_to_remove)
    return G

def edge_rank_update(G,G1_n):
    '''
    :param G:
    :param G1_n: Take the first G1_n edges with the highest absolute value ranking
    :return:
    '''

    # Get all edges and their weights
    edges = list(G.edges(data=True))

    # Get the weights of all edges and sort them, find the top n largest weights as the threshold
    weights = [abs(data['weight']) for _, _, data in edges]
    threshold = np.partition(weights, -G1_n)[-G1_n]

    # Create a new graph, keep the first n edges with the largest absolute values, and reset their weights to 1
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

    :param N_corrpd:
    :param P_corrpd:
    :param zthr:
    :param G1_n:
    :return:
    '''

    ControlNet = get_CorrNet(N_corrpd.values,0)
    CaseNet = get_CorrNet(P_corrpd.values, 0)
    meta_label = list(N_corrpd.columns)

    # 2. CommonNet
    filtered_ControlNet_w, filtered_CaseNet_w = get_CommonNet_weight(ControlNet, CaseNet, meta_label, meta_label)
    c1, c2 = get_CommonNet_weight(ControlNet, CaseNet, meta_label, meta_label)

    # 3.NESH
    NESHlist_weight, X_weight, Y_weight, Z_weight, Inlist_weight, Unlist_weight, Subtrlist_weight, metalist_weight = get_single_NESH_weight(
        filtered_ControlNet_w, filtered_CaseNet_w, zthr,G1_n)

    # 4. Betweenness

    f1 = edge_rank_update(c1,G1_n)
    f2 = edges_updata(c2,zthr)
    DeltaBlist, delt_metalist = get_Betweenness(f1, f2)

    return NESHlist_weight,DeltaBlist, metalist_weight, delt_metalist
