
import numpy as np
import pandas as pd
from scipy.stats import fisher_exact

import math
def ft(num):
    return math.factorial(num)


def fisher_exact_test(a, b, c, d):
    # Calculate combination numbers
    n = a + b + c + d
    comb_ab = math.comb(a + b, a)
    comb_cd = math.comb(c + d, c)
    comb_nc = math.comb(n, a + c)

    # Calculate p-value
    p_value = (comb_ab * comb_cd) / float(comb_nc)  # 将结果转换为浮点数

    return p_value






def organ_FT(Apd,s,result):

    '''
    :param Apd: 集成所有器官的节点 (dataframe)
    :param s:
    :param result: 经过阈值筛选的节点 (screened dataframe)
    :return:
    '''


    allnodes = Apd.index   # 全部节点
    resultnodes = result.index  # 驱动节点

    pvallist = []
    for ss in s:



        organ_A = [i for i in resultnodes if i[0:len(ss)] == ss ]  # 驱动节点在器官A

        a = len(organ_A)
        b = len(resultnodes) - a

        noresultnodes = [k for k in allnodes if k not in resultnodes ]
        noorgan_A = [j for j in noresultnodes if j[0:len(ss)] == ss ]

        c = len(noorgan_A)
        d = len(noresultnodes) - c
        print(a+b+c+d)
        pval1 = (ft(a+b)*ft(c+d)*ft(a+c)*ft(b+d))/(ft(a)*ft(b)*ft(c)*ft(d)*ft(a+b+c+d))

        table = np.array([[a, b], [c, d]])
        pval = fisher_exact(table,alternative='greater')[1]
        # pval1 = fisher_exact_test(a, b, c, d)
        # contingency_table = [[a, b],
        #                      [c, d]]
        #
        # # 执行Fisher精确检验
        # odds_ratio, pval = fisher_exact(contingency_table,'less')
        # print(pval1,pval2,pval)
        pvallist.append(round(pval,5))

    pvallistpd= pd.DataFrame(pvallist)
    pvallistpd.index = s

    return pvallistpd