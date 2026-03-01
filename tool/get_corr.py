

import numpy as np
import pandas as pd


def get_corr(matrix):
    '''

    :param matrix: raw concentration matrix  row -- sample   columns --metabolite
    :param rth: threshold to select corr edges
    :return:
    '''
    matrix = matrix.T
    S = np.corrcoef(matrix)

    if np.sum(np.isnan(S)) != 0:
        S[np.where(np.isnan(S) == True)] = 0

    row, col = np.diag_indices_from(S)
    S[row, col] = 0  # 对角线置零
    # print('get_corr -- ',S.shape)
    # S = np.triu(S, k=0)
    # b = np.where(S >= rth)
    #
    # c = [(b[0][i], b[1][i]) for i in range(len(b[0]))]

    return S


def get_diffcorr(matrix1,matrix2,rth):
    '''

    :param matrix1:  raw -- sample  columns -- metabolites
    :param matrix2:
    :param t:
    :param rth:
    :return: c -- list of differential edges location
    '''

    # matrix1 = matrix1.T
    # matrix2 = matrix2.T


    m1 = get_corr(matrix1)
    m2 = get_corr(matrix2)

    D = m1-m2

    row, col = np.diag_indices_from(D)
    D[row, col] = 0  # 对角线置零
    D = np.triu(D, k=0)  # 转为上三角

    # print('get_diffcorr -- ',D.shape)

    b = np.where(D >= rth)

    c = [(b[0][i], b[1][i]) for i in range(len(b[0]))]


    return  c