import random
import numpy as np
import pandas as pd
from get_CommonNet_weight import get_CommonNet_weight
from get_CommonNet import get_CommonNet
from get_NESH_weight import get_NESH_weight
from get_CorrNet import get_CorrNet
from get_NESH import get_NESH
from get_Betweenness import get_Betweenness
import seaborn as sns
import matplotlib.pyplot as plt
import scipy
from sklearn.cross_decomposition import PLSRegression
from sklearn.model_selection import cross_val_score, KFold
from sklearn.metrics import make_scorer, mean_squared_error




def get_NetShift(Npd, Ppd):
    '''

    :param Npd: 行是样本，列是代谢物
    :param Ppd:
    :return:
    '''

    # 1.计算相关系数矩阵
    N_corrpd = Npd.corr()
    P_corrpd = Ppd.corr()
    # print(N_corrpd)


    ControlNet = get_CorrNet(N_corrpd.values, 0.5)
    CaseNet = get_CorrNet(P_corrpd.values, 0.5)


    meta_label = list(Npd.columns)

    # 2. CommonNet
    filtered_ControlNet_w, filtered_CaseNet_w = get_CommonNet_weight(ControlNet, CaseNet, meta_label, meta_label)
    filtered_ControlNet, filtered_CaseNet = get_CommonNet(ControlNet, CaseNet, meta_label, meta_label)
    # print(filtered_ControlNet_w)
    # print(filtered_CaseNet_w)
    # 3.NESH
    NESHlist_weight, X_weight, Y_weight, Z_weight, Inlist_weight, Unlist_weight, Subtrlist_weight, metalist_weight = get_NESH_weight(
        filtered_ControlNet_w, filtered_CaseNet_w, 0.5)
    NESHlist, X, Y, Z, Inlist, Unlist, Subtrlist, metalist = get_NESH(filtered_ControlNet, filtered_CaseNet)

    # 4. Betweenness
    DeltaBlist, delt_metalist = get_Betweenness(filtered_ControlNet, filtered_CaseNet)
    # print(NESHlist_weight)
    return NESHlist_weight, NESHlist, DeltaBlist, metalist_weight, metalist, delt_metalist