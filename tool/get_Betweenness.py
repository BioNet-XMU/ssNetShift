
import numpy as np
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import seaborn as sns


def get_Betweenness(filtered_g1,filtered_g2):


    betweenness_g1 = nx.betweenness_centrality(filtered_g1)
    betweenness_g2 = nx.betweenness_centrality(filtered_g2)

    min_betweenness_g1 = min(betweenness_g1.values())
    max_betweenness_g1 = max(betweenness_g1.values())

    min_betweenness_g2 = min(betweenness_g2.values())
    max_betweenness_g2 = max(betweenness_g2.values())

    nodelist = filtered_g1.nodes()

    Bscaledlist = []
    metalist = []


    for i in filtered_g1.nodes():
        metalist.append(i)
        Bcalculated_g1 = betweenness_g1.get(i)
        Bcalculated_g2 = betweenness_g2.get(i)



        # Bscaled_g1 = (Bcalculated_g1 - min_betweenness_g1)/(max_betweenness_g1 - min_betweenness_g1)
        # Bscaled_g2 = (Bcalculated_g2 - min_betweenness_g2)/(max_betweenness_g2 - min_betweenness_g2)
        Bscaled_g1 = Bcalculated_g1
        Bscaled_g2 = Bcalculated_g2

        deltaB = Bscaled_g2-Bscaled_g1

        Bscaledlist.append(deltaB)


    return Bscaledlist,metalist