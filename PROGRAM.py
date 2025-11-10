# Step 1: Import Required Libraries
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
import time
import random

# Step 2: Create Network Topology
G = nx.Graph()
edges = [
    ("A", "B", 2), ("A", "C", 3),
    ("B", "D", 4), ("C", "D", 2),
    ("C", "E", 3), ("D", "E", 1),
    ("D", "F", 2), ("E", "F", 3)
]

G.add_weighted_edges_from(edges)
pos = nx.spring_layout(G, seed=42)

# Step 3: Visualization Function
def draw_network(highlight_path=None, title="Network Simulation"):
    plt.clf()
    nx.draw(G, pos, with_labels=True, node_color='lightblue',
            node_size=2000, edge_color='gray')
    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    if highlight_path:
        edges = list(zip(highlight_path, highlight_path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=edges,
                               edge_color='red', width=3)

    plt.title(title)
    plt.pause(1)

# Step 4: Circuit Switching Simulation
def circuit_switch(source, destination):
    print(f"\n Establishing circuit between {source} and {destination}...")
    path = nx.shortest_path(G, source, destination, weight='weight')
    setup_time = random.uniform(50, 150)
    print(f"Path: {' -> '.join(path)} | Setup Delay: {setup_time:.2f} ms")

    draw_network(path, "Circuit Switching: Data Transmission")

    transmission_delay = sum(G[u][v]['weight']*10 for u, v in zip(path, path[1:]))
    total_delay = setup_time + transmission_delay

    print(f" Circuit Data Delivered | Total Delay: {total_delay:.2f} ms\n")
    return total_delay

# Step 5: Packet Switching Simulation
def packet_switch(source, destination):
    print(f"\n Starting packet transmission from {source} to {destination}...")
    path = nx.shortest_path(G, source, destination, weight='weight')

    total_latency = 0
    packet_loss = 0

    for hop in path:
        latency = random.uniform(10, 80)

        if random.random() < 0.1:
            print(f" Packet lost at {hop}, retransmitting...")
            packet_loss += 1
            time.sleep(1)
        else:
            print(f"Packet reached {hop} | Delay: {latency:.2f} ms")
            total_latency += latency

        draw_network(path, f"Packet Switching: {hop}")
        time.sleep(0.5)

    print(f" Packet Delivered | Total Delay: {total_latency:.2f} ms | Retransmissions: {packet_loss}\n")
    return total_latency

# Step 6: Performance Comparison
plt.ion()

circuit_time = circuit_switch("A", "F")
packet_time = packet_switch("A", "F")

plt.ioff()
plt.show()

print("===== PERFORMANCE SUMMARY =====")
print(f"Circuit Switching Total Delay: {circuit_time:.2f} ms")
print(f"Packet Switching Total Delay: {packet_time:.2f} ms")
