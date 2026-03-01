import pandas as pd
import numpy as np
import os
import networkx as nx
'''

net from all pathways

'''

import pandas as pd
import numpy as np
import os
import networkx as nx

'''
拼接网络

构建网络

'''

netlist = ['net1.xlsx', 'net10.xlsx', 'net100.xlsx', 'net101.xlsx', 'net102.xlsx', 'net103.xlsx', 'net104.xlsx',
           'net105.xlsx', 'net106.xlsx', 'net107.xlsx', 'net108.xlsx', 'net109.xlsx', 'net11.xlsx', 'net110.xlsx',
           'net111.xlsx', 'net112.xlsx', 'net113.xlsx', 'net114.xlsx', 'net115.xlsx', 'net116.xlsx', 'net117.xlsx',
           'net118.xlsx', 'net119.xlsx', 'net12.xlsx', 'net120.xlsx', 'net121.xlsx', 'net122.xlsx', 'net123.xlsx',
           'net124.xlsx', 'net125.xlsx', 'net126.xlsx', 'net127.xlsx', 'net128.xlsx', 'net129.xlsx', 'net13.xlsx',
           'net130.xlsx', 'net131.xlsx', 'net132.xlsx', 'net133.xlsx', 'net134.xlsx', 'net135.xlsx', 'net136.xlsx',
           'net137.xlsx', 'net138.xlsx', 'net139.xlsx', 'net140.xlsx', 'net141.xlsx', 'net142.xlsx', 'net143.xlsx',
           'net144.xlsx', 'net145.xlsx', 'net146.xlsx', 'net147.xlsx', 'net148.xlsx', 'net149.xlsx', 'net15.xlsx',
           'net150.xlsx', 'net151.xlsx', 'net152.xlsx', 'net153.xlsx', 'net154.xlsx', 'net155.xlsx', 'net156.xlsx',
           'net157.xlsx', 'net158.xlsx', 'net159.xlsx', 'net16.xlsx', 'net160.xlsx', 'net161.xlsx', 'net162.xlsx',
           'net164.xlsx', 'net166.xlsx', 'net167.xlsx', 'net168.xlsx', 'net169.xlsx', 'net2.xlsx', 'net20.xlsx',
           'net21.xlsx', 'net22.xlsx', 'net23.xlsx', 'net24.xlsx', 'net25.xlsx', 'net26.xlsx', 'net27.xlsx',
           'net28.xlsx', 'net29.xlsx', 'net3.xlsx', 'net30.xlsx', 'net31.xlsx', 'net32.xlsx', 'net33.xlsx',
           'net34.xlsx', 'net35.xlsx', 'net36.xlsx', 'net37.xlsx', 'net38.xlsx', 'net39.xlsx', 'net4.xlsx',
           'net40.xlsx', 'net41.xlsx', 'net42.xlsx', 'net43.xlsx', 'net44.xlsx', 'net45.xlsx', 'net46.xlsx',
           'net47.xlsx', 'net48.xlsx', 'net49.xlsx', 'net5.xlsx', 'net50.xlsx', 'net51.xlsx', 'net52.xlsx',
           'net53.xlsx', 'net54.xlsx', 'net55.xlsx', 'net56.xlsx', 'net57.xlsx', 'net58.xlsx', 'net59.xlsx',
           'net6.xlsx', 'net60.xlsx', 'net61.xlsx', 'net62.xlsx', 'net64.xlsx', 'net65.xlsx', 'net67.xlsx',
           'net68.xlsx', 'net69.xlsx', 'net7.xlsx', 'net70.xlsx', 'net71.xlsx', 'net72.xlsx', 'net73.xlsx',
           'net74.xlsx', 'net75.xlsx', 'net78.xlsx', 'net79.xlsx', 'net8.xlsx', 'net82.xlsx', 'net83.xlsx',
           'net84.xlsx', 'net85.xlsx', 'net87.xlsx', 'net88.xlsx', 'net9.xlsx', 'net91.xlsx', 'net92.xlsx',
           'net93.xlsx', 'net94.xlsx', 'net98.xlsx', 'net99.xlsx']


# netlistpd = pd.DataFrame(netlist)
# netlistpd.to_excel('F:\BrainNet\DataNet\Pathway/文件顺序.xlsx')


mpd = pd.read_excel('F:\BrainNet\DataNet\Pathway/metabolites.xlsx')
nodes = list(mpd['metabolites'])

c = []
filepath = 'F:\BrainNet\DataNet\Pathway/network'
for i, j, pathlist in os.walk(filepath):
    for p in pathlist:
        print(p)
        netlist.append(p)
        netloading = filepath + '/' + p
        npd = pd.read_excel(netloading, header=None)
        substrate = list(npd.loc[:, 5])
        product = list(npd.loc[:,7])

        connect = [(substrate[k],product[k]) for k in range(len(substrate))]
        connectid = [(nodes.index(substrate[k]),nodes.index(product[k])) for k in range(len(substrate))]
        c += connectid


c = list(set(c))
d = [(min(i),max(i)) for i in c]
d = sorted(list(set(d)))
# print(d)
print(len(d))


M = np.zeros((len(nodes),len(nodes)))
for i in d:
    M[i[0],i[1]] = 1
    M[i[1],i[0]] = 1

Mpd = pd.DataFrame(M)
Mpd.to_excel('F:\BrainNet\DataNet\Pathway/network.xlsx')



# 最大联通子图


GMG_graph = nx.from_numpy_array(M)
largest = max(nx.connected_components(GMG_graph), key=len)
largest_connected_subgraph = GMG_graph.subgraph(largest)

nodes2 = [nodes[i] for i in largest_connected_subgraph.nodes()]
nodes2 = sorted(list(set(nodes2)))
nodes2 = list(set(nodes2))

# print(nodes2)
# print(len(nodes2),len(set(nodes2)))
# print(len(largest_connected_subgraph.edges()))

nodes2pd = pd.DataFrame(nodes2)
nodes2pd.to_excel('F:\BrainNet\DataNet\Pathway/largest_metabolites.xlsx')


N = np.zeros((len(nodes2), len(nodes2)))
for i in largest_connected_subgraph.edges():
    a = nodes[i[0]]
    b = nodes[i[1]]
    # print(a,b)
    aa = nodes2.index(a)
    bb = nodes2.index(b)
    print(aa,bb)
    N[aa, bb] = 1
    N[bb,aa] = 1
Npd = pd.DataFrame(N)
Npd.to_excel('F:\BrainNet\DataNet\Pathway/largest_network.xlsx')


'''

net from pathways that share common metabolites with MSI dataset

'''


import networkx as nx
import pandas as pd
import numpy as np


# # 1.load the basic network
# Netpd = pd.read_excel('F:\BrainNet\DataNet\Pathway/largest_network.xlsx',header=None)
# Net = Netpd.values


Hitnetlist = ['net1.xlsx', 'net100.xlsx', 'net101.xlsx', 'net104.xlsx', 'net105.xlsx', 'net106.xlsx', 'net11.xlsx',
              'net110.xlsx', 'net111.xlsx', 'net112.xlsx', 'net114.xlsx', 'net115.xlsx', 'net116.xlsx', 'net117.xlsx',
              'net119.xlsx', 'net12.xlsx', 'net120.xlsx', 'net121.xlsx', 'net123.xlsx', 'net124.xlsx', 'net128.xlsx',
              'net136.xlsx', 'net139.xlsx', 'net141.xlsx', 'net148.xlsx', 'net149.xlsx', 'net15.xlsx', 'net150.xlsx',
              'net151.xlsx', 'net157.xlsx', 'net158.xlsx', 'net159.xlsx', 'net16.xlsx', 'net161.xlsx', 'net2.xlsx',
              'net20.xlsx', 'net21.xlsx', 'net23.xlsx', 'net24.xlsx', 'net27.xlsx', 'net28.xlsx', 'net29.xlsx',
              'net3.xlsx', 'net30.xlsx', 'net31.xlsx', 'net32.xlsx', 'net33.xlsx', 'net35.xlsx', 'net39.xlsx',
              'net4.xlsx', 'net40.xlsx', 'net41.xlsx', 'net43.xlsx', 'net47.xlsx', 'net48.xlsx', 'net5.xlsx',
              'net54.xlsx', 'net55.xlsx', 'net56.xlsx', 'net58.xlsx', 'net59.xlsx', 'net6.xlsx', 'net60.xlsx',
              'net61.xlsx', 'net68.xlsx', 'net7.xlsx', 'net8.xlsx', 'net84.xlsx', 'net85.xlsx', 'net87.xlsx',
              'net91.xlsx', 'net92.xlsx', 'net94.xlsx', 'net98.xlsx']
c = []
filepath = 'F:\BrainNet\DataNet\Pathway/network'

mpd = pd.read_excel('F:\BrainNet\DataNet\Hit\metabolites.xlsx')
nodes = list(mpd['metabolites'])
print(nodes)
for p in Hitnetlist:

    netloading = filepath + '/' + p
    npd = pd.read_excel(netloading, header=None)
    substrate = list(npd.loc[:, 5])
    product = list(npd.loc[:,7])

    connect = [(substrate[k],product[k]) for k in range(len(substrate))]
    connectid = [(nodes.index(substrate[k]),nodes.index(product[k])) for k in range(len(substrate))]
    c += connectid

c = list(set(c))
d = [(min(i),max(i)) for i in c]
d = sorted(list(set(d)))
# print(d)
print(len(d))

M = np.zeros((len(nodes),len(nodes)))
print('ok')
for i in d:
    M[i[0],i[1]] = 1
    M[i[1],i[0]] = 1

Mpd = pd.DataFrame(M)
Mpd.to_excel('F:\BrainNet\DataNet\Hit/network.xlsx')


# 最大联通子图


GMG_graph = nx.from_numpy_array(M)
largest = max(nx.connected_components(GMG_graph), key=len)
largest_connected_subgraph = GMG_graph.subgraph(largest)

nodes2 = [nodes[i] for i in largest_connected_subgraph.nodes()]
nodes2 = sorted(list(set(nodes2)))

# print(nodes2)
# print(len(nodes2),len(set(nodes2)))
# print(len(largest_connected_subgraph.edges()))

nodes2pd = pd.DataFrame(nodes2)
nodes2pd.to_excel('F:\BrainNet\DataNet\Hit/largest_metabolites.xlsx')


N = np.zeros((len(nodes2), len(nodes2)))
for i in largest_connected_subgraph.edges():
    a = nodes[i[0]]
    b = nodes[i[1]]
    # print(a,b)
    aa = nodes2.index(a)
    bb = nodes2.index(b)
    print(aa,bb)
    N[aa, bb] = 1
    N[bb,aa] = 1
Npd = pd.DataFrame(N)
Npd.to_excel('F:\BrainNet\DataNet\Hit/largest_network.xlsx')


'''

generate pathway -- metabolites and related numbers of contained 

'''


# import KEGGID from MSI dataset

Apd = pd.read_excel('F:\BrainNet\DataNet/raw metabolite Pubchem ID (可用).xlsx')
KEGGID = list(Apd['KEGG'])

# import metaolite list from largest_network
mpd = pd.read_excel('F:\BrainNet\DataNet\Hit\largest_metabolites.xlsx')
nodes = list(mpd['metabolites'])




pathwayname = []
contain = []
hit = []
contain2 = []
hit2= []
filepath = 'F:\BrainNet\DataNet\Hit\path'
for i, j, pathlist in os.walk(filepath):
    for p in pathlist:
        print(p)
        netloading = filepath + '/' + p
        npd = pd.read_excel(netloading, header=None)
        substrate = list(npd.loc[:, 5])
        product = list(npd.loc[:,7])

        m = substrate + product
        m = sorted(list(set(m)))
        n = [q for q in m if q in nodes]
        contain2.append(n)
        pathwayname.append(npd.loc[0,1])  # 通路名称

        contain.append(len(n))    # 通路化合物数(最大子图)

        hitlist = [k for k in n if k in KEGGID]
        h = len(hitlist)  # Hit代谢物数
        print(h)
        hit.append(h)
        hit2.append(hitlist)

data = {'PathwayName':pathwayname,'代谢物数量(最大图)':contain,'代谢物(最大图)':contain2,'Hit number':hit,'Hit':hit2}
# data = {'PathwayName':pathwayname,'代谢物数量(最大图)':contain,'Hit number':hit,}
datapd = pd.DataFrame(data)
datapd.to_excel('F:\BrainNet\DataNet\Hit/通路所含代谢物数量&&检测数量(最大图).xlsx')


