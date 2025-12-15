import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

G = nx.Graph()

edges = [
    ("Terminal_1", "Warehouse_1", 25),
    ("Terminal_1", "Warehouse_2", 20),
    ("Terminal_1", "Warehouse_3", 15),
    ("Terminal_2", "Warehouse_3", 15),
    ("Terminal_2", "Warehouse_4", 30),
    ("Terminal_2", "Warehouse_2", 10),
    ("Warehouse_1", "Shop_1", 15),
    ("Warehouse_1", "Shop_2", 10),
    ("Warehouse_1", "Shop_3", 20),
    ("Warehouse_2", "Shop_4", 15),
    ("Warehouse_2", "Shop_5", 10),
    ("Warehouse_2", "Shop_6", 25),
    ("Warehouse_3", "Shop_7", 20),
    ("Warehouse_3", "Shop_8", 15),
    ("Warehouse_3", "Shop_9", 10),
    ("Warehouse_4", "Shop_10", 20),
    ("Warehouse_4", "Shop_11", 10),
    ("Warehouse_4", "Shop_12", 15),
    ("Warehouse_4", "Shop_13", 5),
    ("Warehouse_4", "Shop_14", 10),
]

G.add_weighted_edges_from(edges)

pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True, font_weight="bold")
labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.show()
