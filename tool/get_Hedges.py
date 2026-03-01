


import numpy as np
import pandas as pd
import math



def get_Hedges(X,Y):

    '''

    :param X: Control matrix, row to metabolites,column to samples
    :param Y:
    :return:
    '''

    ES = []

    for i in range(Y.shape[0]):
        uY = np.mean(Y[i, :])
        uX = np.mean(X[i, :])

        nY = Y.shape[1]
        nX = X.shape[1]
        f1 = (nX - 1) * np.var(X[i, :]) + (nY - 1) * np.var(Y[i, :])  # 算数平均值   方差
        f2 = nX + nY - 2
        pooled = math.sqrt((f1 / f2) * (1 / nX + 1 / nY))

        k = 1 - 3 / (4 * (nX + nY) - 9)
        es = abs(((uY - uX) * k) / pooled)

        ES.append(es)

    res = [round(q/np.sum(ES),5) for q in ES]

    # 20231015.py使用
    # res = [k for k in ES if abs(k)>=2.58]
    # resid = [kk for kk in range(X.shape[0]) if abs(kk) >= 1.96]
    # return res,resid

    return ES



def get_Hedges_clusters(X,Y,rth):

    '''

    :param X: Control matrix, row to metabolites,column to samples
    :param Y:
    :return:
    '''

    ES = []  # 原本应该输出的是有绝对值的

    for i in range(Y.shape[0]):
        uY = np.mean(Y[i, :])
        uX = np.mean(X[i, :])

        nY = Y.shape[1]
        nX = X.shape[1]
        f1 = (nX - 1) * np.var(X[i, :]) + (nY - 1) * np.var(Y[i, :])  # 算数平均值   方差
        f2 = nX + nY - 2
        pooled = math.sqrt((f1 / f2) * (1 / nX + 1 / nY))

        k = 1 - 3 / (4 * (nX + nY) - 9)
        es = abs(((uY - uX) * k) / pooled)

        ES.append(es)



    # 20231015.py使用
    res = [k for k in ES if abs(k)>=rth]
    resid = [kk for kk in range(X.shape[0]) if ES[kk] >= rth]
    return res,resid

