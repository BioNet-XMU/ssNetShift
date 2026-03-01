
import matplotlib
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, dendrogram
from scipy.cluster import hierarchy





def hierarchy_analysis(samples, method='average'):
    mergings = linkage(samples, method=method)
    fig = plt.figure(figsize=(10, 2.5))
    Z = mergings
    dflt_col = "#808080"  # Unclustered gray
    D_leaf_colors = {"attr_1": dflt_col,

                     "attr_4": "#B061FF",  # Cluster 1 indigo
                     "attr_5": "#B061FF",
                     "attr_2": "#B061FF",
                     "attr_8": "#B061FF",
                     "attr_6": "#B061FF",
                     "attr_7": "#B061FF",

                     "attr_0": "#61ffff",  # Cluster 2 cyan
                     "attr_3": "#61ffff",
                     "attr_9": "#61ffff",
                     }

    dendrogram(mergings,
               color_threshold=2.7,

               leaf_rotation=90,
               leaf_font_size=10,
               above_threshold_color='black',

               )
    hierarchy.set_link_color_palette(["#B061FF", "#61ffff"])
    # plt.title('hierarchical clustering for cancer group', fontsize=14)
    # plt.xlabel('samples', fontsize=16)
    # plt.tick_params(axis='y', direction='out', length=10, width=7, pad=4, labelsize=20, )
    # plt.plot(width=50)
    plt.show()
    # fig.savefig('E:\BIONET\DN_Enrichment\Figure/20230218_2.svg', dpi=600, format='svg')
    return mergings