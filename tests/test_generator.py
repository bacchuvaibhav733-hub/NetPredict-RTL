import pytest
import networkx as nx
from src.dataset_generator import generate_synthetic_mapped_netlist

def test_graph_generation():
    G = generate_synthetic_mapped_netlist(num_nodes=100, seed=42)
    assert isinstance(G, nx.DiGraph)
    assert G.number_of_nodes() == 100
    assert nx.is_directed_acyclic_graph(G)

def test_node_attributes():
    G = generate_synthetic_mapped_netlist(num_nodes=50, seed=42)
    for node, data in G.nodes(data=True):
        assert 'type' in data
        assert 'x' in data
        assert 'y' in data

def test_delay_values():
    G = generate_synthetic_mapped_netlist(num_nodes=50, seed=42)
    for u, v, data in G.edges(data=True):
        assert 'true_delay_ns' in data
        assert data['true_delay_ns'] > 0
