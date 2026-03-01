

import numpy as np
import pandas as pd
import os

def get_initia_value(con_matrix,loci,locj):
    '''

    :param con_matrix: concentration matric about metabolites, 16*130 here uesed
    :param loci: edge metabolite pairs(i,j) --  index i
    :param locj: edge metabolite pairs(i,j)  --  index j
    :return:
    '''

    s = np.sum(con_matrix[:,loci])+np.sum(con_matrix[:,locj])

    i = round(np.sum(con_matrix[:,loci])/s,4)
    j = round(np.sum(con_matrix[:,locj])/s,4)


    return [i,j]

def get_PA(filepath,nodes,x):
    '''

    :param filepath: pathway loading
    :param nodes: all metabolites list in largest_metwork
    :param x: all metabolites vector after RW
    :return:
    '''
    alls = []
    for i, j, pathlist in os.walk(filepath):
        for p in pathlist:
            s = 0
            netloading = filepath + '/' + p
            npd = pd.read_excel(netloading, header=None)
            substrate = list(npd.loc[:, 5])
            product = list(npd.loc[:, 7])

            cpd = list(set(substrate + product))
            cpd_nodes = [q for q in cpd if q in nodes]

            cpd_nodes_id = [nodes.index(k) for k in cpd_nodes]
            for n in cpd_nodes_id:
                s += x[n]
            alls.append(s)

    return alls



def get_integrate_Matrix(Matrixlist):

    c = Matrixlist[0]

    for i in range(1,len(Matrixlist)):

        c = np.hstack((c,Matrixlist[i]))

    return c