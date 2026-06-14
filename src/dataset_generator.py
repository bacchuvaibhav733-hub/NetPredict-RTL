import os
import networkx as nx
import numpy as np
import pandas as pd
from tqdm import tqdm

def generate_synthetic_mapped_netlist(num_nodes=500, seed=42):
    """
    Generates a Directed Acyclic Graph (DAG) representing a technology-mapped
    FPGA netlist (LUTs and FFs).
    It simulates 'true' routing delays based on hop-count and congestion.
    """
    np.random.seed(seed)
    
    # 1. Generate base DAG
    G = nx.gnp_random_graph(num_nodes, p=0.015, directed=True)
    G = nx.DiGraph([(u, v) for (u, v) in G.edges() if u < v]) # Force DAG
    
    # 2. Assign node types
    for node in G.nodes():
        G.nodes[node]['type'] = np.random.choice(['LUT', 'FF', 'DSP', 'BRAM'], p=[0.7, 0.2, 0.05, 0.05])
        
    # 3. Simulate Placement Coordinates (X, Y on FPGA fabric)
    # Highly connected nodes end up physically closer (force-directed layout mimic)
    pos = nx.spring_layout(G, seed=seed)
    for node in G.nodes():
        G.nodes[node]['x'] = pos[node][0] * 100
        G.nodes[node]['y'] = pos[node][1] * 100
        
    # 4. Simulate True Routing Delay (The target variable 'y')
    # Real delay = intrinsic_delay + routing_delay
    # routing_delay = Euclidean distance + congestion penalty
    edge_data = []
    
    # Calculate crude congestion (number of edges passing near a node)
    node_centrality = nx.betweenness_centrality(G)
    
    for u, v in G.edges():
        dist = np.sqrt((G.nodes[u]['x'] - G.nodes[v]['x'])**2 + (G.nodes[u]['y'] - G.nodes[v]['y'])**2)
        
        # Base physical delay
        base_delay = 0.5 + (dist * 0.02)
        
        # Congestion penalty: if routing through high-traffic nodes, delay increases non-linearly
        congestion_penalty = (node_centrality[u] + node_centrality[v]) * 50
        
        # Intrinsic LUT/FF delay
        intrinsic = 0.2 if G.nodes[u]['type'] == 'LUT' else 0.1
        
        true_delay = base_delay + congestion_penalty + intrinsic + np.random.normal(0, 0.05) # Add noise
        
        G[u][v]['true_delay_ns'] = max(0.1, true_delay)
        
    return G

def save_netlist_dataset(num_graphs=10, output_dir="data/raw"):
    os.makedirs(output_dir, exist_ok=True)
    
    all_edges = []
    
    print("[*] Generating synthetic mapped netlists...")
    for i in tqdm(range(num_graphs)):
        G = generate_synthetic_mapped_netlist(num_nodes=np.random.randint(300, 800), seed=i)
        
        for u, v, data in G.edges(data=True):
            all_edges.append({
                "graph_id": i,
                "src_node": u,
                "dst_node": v,
                "src_type": G.nodes[u]['type'],
                "dst_type": G.nodes[v]['type'],
                "true_delay_ns": data['true_delay_ns']
            })
            
    df = pd.DataFrame(all_edges)
    output_path = os.path.join(output_dir, "simulated_delays.csv")
    df.to_csv(output_path, index=False)
    
    # Also save the graphs structure
    nx.write_gml(G, os.path.join(output_dir, "sample_netlist.gml"))
    
    print(f"[+] Dataset generated: {len(df)} nets across {num_graphs} designs. Saved to {output_path}")
    return df

if __name__ == "__main__":
    save_netlist_dataset()
