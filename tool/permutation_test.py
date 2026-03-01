
import random
import numpy as np
import pandas as pd
from get_corr import get_diffcorr
from get_Hedges import get_Hedges
from tool import get_initia_value,get_PA,get_integrate_Matrix

# permutaion for correlation matrix
def permu_test_corr(matrix ,t ,rth,origin_c):
    '''

    :param matrix: row to sample, columns to metabolits
    :param t: repeating times
    :return:  location (x,y) of each corr egdes
    '''

    matrix = pd.DataFrame(matrix)

    clist = []
    for tt in range(t):
        rankID = random.sample(range(0, matrix.shape[1]), matrix.shape[1])

        M = matrix.reindex(columns=rankID)
        MM = M.values
        MM = MM.T

        S = np.corrcoef(MM)

        if np.sum(np.isnan(S)) != 0:
            S[np.where(np.isnan(S) == True)] = 0

        row, col = np.diag_indices_from(S)
        S[row, col] = 0  # 对角线置零
        S = np.triu(S, k=0)
        b = np.where(S >= rth)

        c = [(b[0][i], b[1][i]) for i in range(len(b[0]))]

        clist.append(c)

    pval = []
    for i in origin_c:
        n = 0
        for j in clist:
            if i in j:
                n += 1
        nn = round(n/1000,4)
        pval.append(nn)

    return  pval





# permutation test for diffcorr matrix
def permu_test_diffcorr(matrix1,matrix2,t,rth,origin_c):
    '''

    :param matrix1: raw concentration matrix1  raw--sample,columns--metabolites
    :param matrix2: raw concentration matrix1
    :param rth: threshold for selecting differential edges
    :param orgin_c: orginal results for differential edges
    :return: corresponding pval for orgin_c
    '''

    matrix1 = pd.DataFrame(matrix1)
    matrix2 = pd.DataFrame(matrix2)


    clist = []

    for i in range(t):

        rankID1 = random.sample(range(0, matrix1.shape[1]), matrix1.shape[1])
        M1 = matrix1.reindex(columns=rankID1)

        rankID2 = random.sample(range(0, matrix2.shape[1]), matrix2.shape[1])
        M2 = matrix2.reindex(columns=rankID2)

        MM1 = M1.values
        # MM1 = MM1.T

        MM2 = M2.values
        # MM2= MM2.T

        c = get_diffcorr(MM1,MM2,rth)

        clist.append(c)

    pval = []
    for i in origin_c:
        n = 0
        for j in clist:
            if i in j:
                n += 1
        nn = round(n / t, 4)
        pval.append(nn)

    return pval



def permu_test_PA(ES,nodes,nodesID,A,filepath,K,pathnum):
    '''

    :param C1:
    :param C2:
    :param nodes:
    :param nodesID:
    :param A:
    :param filepath:
    :param K:
    :param pathnum:
    :return:
    '''

    M = np.zeros((pathnum, K))
    for i in range(K):
        print('PermuTest --- ', i)
        # C = np.hstack((C1, C2))
        # rankID = random.sample(range(0, C.shape[0]), C.shape[0])
        # Cpd = pd.DataFrame(C)
        # newCpd = Cpd.reindex(index=rankID)
        # C = newCpd.values

        # newC1 = C[:, 0:C1.shape[1]]
        # newC2 = C[:, (C1.shape[1]):]

        # ES = get_Hedges(newC1, newC2)
        random.shuffle(ES)
        # print(ES)
        q = np.zeros(len(nodes))  # 已经归一化
        q[nodesID] = ES

        x = A.dot(q)
        PA = get_PA(filepath, nodes, x)

        M[:, i] = PA

    Mpd = pd.DataFrame(M)

    return Mpd


























