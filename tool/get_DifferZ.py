
import math
import numpy as np
import pandas as pd


def get_DifferZ(Y,X,nY,nX,rth):
    '''

    :param Y:
    :param X:
    :param nY:  sample size of Y
    :param nX:  sample size of X
    :return:
    '''
    PCCY = np.corrcoef(Y)  # 计算Y组的pearson相关性
    PCCX = np.corrcoef(X)


    f1 = 0.5*(np.log((1+PCCY)/(1-PCCY+1e-17)))
    f2 = 0.5*(np.log((1+PCCX)/(1-PCCX+1e-17)))

    f3 = math.sqrt(1/(nX-3) + 1/(nY-3))

    DifferZ = (f1-f2)/(f3+1e-17)  # 防止分母为0

    DZ = np.triu(DifferZ)         # 因为是对称矩阵，所以转成上三角就可
    DZ = abs(DZ)   #绝对值
    row, col = np.diag_indices_from(DZ)
    DZ[row, col] = 0  # 对角线置零
    t = []
    nt = []
    for i in range(len(DZ)):
        for j in range(len(DZ)):
            if (DZ[i, j] >= rth) and i!=j:
                t.append((i, j))
            elif (DZ[i,j] < rth):
                nt.append((i,j))

    return t