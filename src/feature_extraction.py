import os
import pandas as pd
import numpy as np
import networkx as nx
from tqdm import tqdm

def extract_features(raw_data_path="data/raw/simulated_delays.csv", output_path="data/processed/features.csv"):
    if not os.path.exists(raw_data_path):
        raise FileNotFoundError(f"Raw data not found at {raw_data_path}. Run dataset_generator.py first.")
        
    print("[*] Loading raw dataset for feature extraction...")
    df = pd.read_csv(raw_data_path)
    
    # We will reconstruct the graphs to calculate graph-theoretic features
    all_features = []
    
    graph_ids = df['graph_id'].unique()
    
    print("[*] Extracting graph-theoretic features per netlist...")
    for gid in tqdm(graph_ids):
        sub_df = df[df['graph_id'] == gid]
        
        G = nx.DiGraph()
        for _, row in sub_df.iterrows():
            G.add_edge(row['src_node'], row['dst_node'])
            
        # Graph-level metrics
        in_degrees = dict(G.in_degree())
        out_degrees = dict(G.out_degree())
        pagerank = nx.pagerank(G, alpha=0.85)
        betweenness = nx.betweenness_centrality(G)
        
        # Calculate depth (longest path from any source)
        depths = {}
        for node in nx.topological_sort(G):
            preds = list(G.predecessors(node))
            if not preds:
                depths[node] = 0
            else:
                depths[node] = max([depths[p] for p in preds]) + 1
                
        for _, row in sub_df.iterrows():
            u = row['src_node']
            v = row['dst_node']
            
            # Structural features of the Source
            src_in_deg = in_degrees[u]
            src_out_deg = out_degrees[u]
            src_pr = pagerank[u]
            src_bw = betweenness[u]
            src_depth = depths[u]
            
            # Structural features of the Destination
            dst_in_deg = in_degrees[v]
            dst_out_deg = out_degrees[v]
            dst_pr = pagerank[v]
            dst_bw = betweenness[v]
            dst_depth = depths[v]
            
            # One-hot encode types
            src_type_lut = 1 if row['src_type'] == 'LUT' else 0
            src_type_ff = 1 if row['src_type'] == 'FF' else 0
            dst_type_lut = 1 if row['dst_type'] == 'LUT' else 0
            dst_type_ff = 1 if row['dst_type'] == 'FF' else 0
            
            all_features.append({
                "src_in_deg": src_in_deg,
                "src_out_deg": src_out_deg,
                "src_pr": src_pr,
                "src_bw": src_bw,
                "src_depth": src_depth,
                "src_type_lut": src_type_lut,
                "src_type_ff": src_type_ff,
                "dst_in_deg": dst_in_deg,
                "dst_out_deg": dst_out_deg,
                "dst_pr": dst_pr,
                "dst_bw": dst_bw,
                "dst_depth": dst_depth,
                "dst_type_lut": dst_type_lut,
                "dst_type_ff": dst_type_ff,
                "target_delay_ns": row['true_delay_ns']
            })
            
    features_df = pd.DataFrame(all_features)
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    features_df.to_csv(output_path, index=False)
    print(f"[+] Features extracted and saved to {output_path} ({len(features_df)} rows).")

if __name__ == "__main__":
    extract_features()
