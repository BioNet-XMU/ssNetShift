

import numpy as np
import pandas as pd
import os
import networkx as nx

filepath = 'F:\OrganNet\Dataset\path2'
# nodes = []
# for i, j, pathlist in os.walk(filepath):
#     for p in pathlist:
#         s = 0
#         netloading = filepath + '/' + p
#         npd = pd.read_excel(netloading, header=None)
#         substrate = list(npd.loc[:, 5])
#         product = list(npd.loc[:, 7])
#
#         nodes += substrate
#         nodes += product
#
# nodes = sorted(list(set(nodes)))
# nodespd = pd.DataFrame(nodes)
# nodespd.to_excel('F:\OrganNet\Dataset/network2/metabolites.xlsx')


















nodespd = pd.read_excel('F:\OrganNet\Dataset/network2/metabolites.xlsx')

nodes = list(nodespd['nodes'])

# Opd = pd.read_excel('F:\OrganNet\Dataset/overlap_cpd_organ.xlsx')
# KEGGID = list(Opd['KEGG ID'])
# print(KEGGID)
# # print(len(nodes))
#
# M = np.zeros((len(nodes),len(nodes)))
# E = []
# N = []
# for i, j, pathlist in os.walk(filepath):
#     for p in pathlist:
#         s = 0
#         netloading = filepath + '/' + p
#         npd = pd.read_excel(netloading, header=None)
#         substrate = list(npd.loc[:, 5])
#         product = list(npd.loc[:, 7])
#
#         edges = [(min(substrate[i],product[i]),max(substrate[i],product[i])) for i in range(len(substrate))]
#         E += edges
#
# E = list(set(E))
# print('ok')
# for e in E:
#     e1 = nodes.index(e[0])
#     e2 = nodes.index(e[1])
#     if e1!=e2:
#         M[e1,e2] = 1
#         M[e2,e1] = 1
#
# Mpd = pd.DataFrame(M)
# Mpd.to_excel('F:\OrganNet\Dataset/network2/network.xlsx')



# Mpd= pd.read_excel('F:\OrganNet\Dataset/network2/network.xlsx',header=None)
# M = Mpd.values
#
# GMG_graph = nx.from_numpy_array(M)
# largest = max(nx.connected_components(GMG_graph), key=len)
# largest_connected_subgraph = GMG_graph.subgraph(largest)
# #
# nodes2 = [nodes[i] for i in largest_connected_subgraph.nodes()]
# nodes2 = sorted(list(set(nodes2)))
# nodes2pd = pd.DataFrame(nodes2)
# nodes2pd.to_excel('F:\OrganNet\Dataset/network2/largest_metabolites.xlsx')
#
#
#
# N = np.zeros((len(nodes2), len(nodes2)))
# for i in largest_connected_subgraph.edges():
#     a = nodes[i[0]]
#     b = nodes[i[1]]
#     # print(a,b)
#     aa = nodes2.index(a)
#     bb = nodes2.index(b)
#     print(aa,bb)
#     if aa!=bb:
#
#         N[aa, bb] = 1
#         N[bb,aa] = 1
# Npd = pd.DataFrame(N)
# Npd.to_excel('F:\OrganNet\Dataset/network2/largest_network.xlsx')


# pathwayname = []
# contain = []
# hit = []
# contain2 = []
# hit2= []
# filepath = 'F:\OrganNet\Dataset\path'
# for i, j, pathlist in os.walk(filepath):
#     for p in pathlist:
#         print(p)
#         netloading = filepath + '/' + p
#         npd = pd.read_excel(netloading, header=None)
#         substrate = list(npd.loc[:, 5])
#         product = list(npd.loc[:,7])
#
#         m = substrate + product
#         m = sorted(list(set(m)))
#         n = [q for q in m if q in nodes]
#         contain2.append(n)
#         pathwayname.append(npd.loc[0,1])  # 通路名称
#
#         contain.append(len(n))    # 通路化合物数(最大子图)
#
#         hitlist = [k for k in n if k in KEGGID]
#         h = len(hitlist)  # Hit代谢物数
#         print(h)
#         hit.append(h)
#         hit2.append(hitlist)
#
# data = {'PathwayName':pathwayname,'代谢物数量(最大图)':contain,'代谢物(最大图)':contain2,'Hit number':hit,'Hit':hit2}
# # data = {'PathwayName':pathwayname,'代谢物数量(最大图)':contain,'Hit number':hit,}
# datapd = pd.DataFrame(data)
# datapd.to_excel('F:\OrganNet\Dataset/network/通路所含代谢物数量&&检测数量(最大图).xlsx')