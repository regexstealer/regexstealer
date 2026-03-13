import numpy as np
from HiPart.clustering import MDH
from sklearn.datasets import make_blobs
import pandas as pd
import random




def cluster(payload,max_clusters_number,cluster_type = 1):

    try:
        if cluster_type == 1:
            print("Clustering using MDH algorithm")

            clustered_class = MDH(max_clusters_number=max_clusters_number, random_state=0).fit_predict(payload)
            #print("type(clustered_class):",type(clustered_class))
            #print(clustered_class)


        elif cluster_type == 2:
            print("Clustering using KMeans algorithm")
            from sklearn.cluster import KMeans
            clustered_class = KMeans(n_clusters=max_clusters_number, random_state=0).fit(payload).labels_

        elif cluster_type == 3:
            print("Clustering using AgglomerativeClustering algorithm")
            from sklearn.cluster import AgglomerativeClustering
            clustered_class = AgglomerativeClustering(n_clusters=max_clusters_number).fit_predict(payload)
        elif cluster_type == 4:
            print("Clustering using GaussianMixture algorithm")
            from sklearn.mixture import GaussianMixture
            clustered_class = GaussianMixture(n_components=max_clusters_number, random_state=0).fit_predict(payload)
        elif cluster_type == 5:
            print("Clustering using Birch algorithm")
            from sklearn.cluster import Birch
            clustered_class = Birch(n_clusters=max_clusters_number).fit_predict(payload)


    except RuntimeError:
        print("!!!!!!!!!!!!!!!!!!!!!!!error!!!!!!!!!!!!!!!!")
        clustered_class = np.array([0.0] * len(payload))

    # for i in range(len(clustered_class)):
    #     print("i:",i)
    #     print("clustered_class[i]:",clustered_class[i])
    return clustered_class


def cluster_selection(payload,label1,max_clusters_number =9,selection_number=2000,cluster_type = 1):
    clustered_class = cluster(payload,max_clusters_number,cluster_type)
    clustered_class = clustered_class.tolist()

    x = selection_number

    grouped = {}
    for i, label in enumerate(clustered_class):
        if label not in grouped:
            grouped[label] = []
        grouped[label].append(i)

    group_counts = {label: len(indices) for label, indices in grouped.items()}

    selected_indices = []
    total_samples = 0

    base_count = x // len(group_counts)
    extra_count = x % len(group_counts)

    selected_num = [0]*len(group_counts)

    while(selection_number >len(selected_indices)):
        for i in range(len(grouped)):
            if selected_num[i] < len(grouped[i]):
                selected_indices.append(grouped[i][selected_num[i]])
                selected_num[i] = selected_num[i]+1

    selected_indices.sort()

    selected_payload = [payload[i] for i in selected_indices]
    selected_label1 = [label1[i] for i in selected_indices]
    selected_label2 = [clustered_class[i] for i in selected_indices]

    return selected_payload,selected_label1,selected_label2,selected_indices