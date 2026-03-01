

import numpy as np
import pandas as pd

def get_NESH(filtered_G1,filtered_G2):

    '''

    :param filtered_G1:两个图的节点是一样的
    :param filtered_G2:
    :return:
    '''
    NESHlist = []
    Xlist = []
    Ylist = []
    Zlist = []

    Inlist = []
    Unlist = []
    Subtrlist= []

    metalist = []

    for i in filtered_G1.nodes():

        metalist.append(i)

        g1_neigh = list(filtered_G1.neighbors(i))
        g2_neigh = list(filtered_G2.neighbors(i))

        # step-1
        union_set = set(g1_neigh).union(g2_neigh)
        intersection_set = set(g1_neigh).intersection(g2_neigh)

        if len(union_set) != 0:
            X = len(intersection_set)/len(union_set)

            # step-2
            g2_g1_neigh = [j for j in g2_neigh if j not in g1_neigh] #属于g2但是不属于g1的对象
            degrees = dict(filtered_G2.degree())
            max_degree_node = max(degrees, key=degrees.get)
            max_degree = degrees[max_degree_node]
            if max_degree == 0:
                Y =0
            else:

                Y = len(g2_g1_neigh)/max_degree

            # step-3
            Z = len(g2_g1_neigh)/len(union_set)

            nesh = 1-(X-(Y+Z))
            NESHlist.append(nesh)

            Xlist.append(X)
            Ylist.append(Y)
            Zlist.append(Z)
            Inlist.append(len(intersection_set))
            Unlist.append(len(union_set))
            Subtrlist.append(len(g2_g1_neigh))


        elif len(union_set) == 0:
            NESHlist.append('null')
            Xlist.append('null')
            Ylist.append('null')
            Zlist.append('null')
            Inlist.append('null')
            Unlist.append('null')
            Subtrlist.append('null')

    return NESHlist,Xlist,Ylist,Zlist,Inlist,Unlist,Subtrlist,metalist