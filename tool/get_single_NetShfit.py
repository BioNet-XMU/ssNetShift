import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from get_lioness import get_lioness
from get_CommonNet_weight import get_CommonNet_weight
from get_CommonNet import get_CommonNet
from get_NESH_weight import get_NESH_weight
from get_CorrNet import get_CorrNet
from get_NESH import get_NESH
from get_Betweenness import get_Betweenness
from sklearn.metrics import jaccard_score
import seaborn as sns
from scipy.cluster.hierarchy import fcluster
plt.rcParams['font.family'] = 'SimHei'


def get_single_NetShfit(N_corrpd,P_corrpd):
    '''

    :param N_corrpd: 健康  行是代谢物  列是样本
    :param P_corrpd:
    :return:
    '''

    ControlNet = get_CorrNet(N_corrpd.values, 0.5)
    CaseNet = get_CorrNet(P_corrpd.values, 0.5)

    meta_label = list(N_corrpd.columns)


    # 2. CommonNet
    filtered_ControlNet_w, filtered_CaseNet_w = get_CommonNet_weight(ControlNet, CaseNet, meta_label, meta_label)
    filtered_ControlNet, filtered_CaseNet = get_CommonNet(ControlNet, CaseNet, meta_label, meta_label)

    # 3.NESH
    NESHlist_weight, X_weight, Y_weight, Z_weight, Inlist_weight, Unlist_weight, Subtrlist_weight, metalist_weight = get_NESH_weight(
        filtered_ControlNet_w, filtered_CaseNet_w, 0.5)
    # NESHlist, X, Y, Z, Inlist, Unlist, Subtrlist, metalist = get_NESH(filtered_ControlNet, filtered_CaseNet)

    # 4. Betweenness

    DeltaBlist, delt_metalist = get_Betweenness(filtered_ControlNet, filtered_CaseNet)

    return NESHlist_weight,DeltaBlist, metalist_weight, delt_metalist