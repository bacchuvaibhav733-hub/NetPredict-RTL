#!/usr/bin/env python3

import os
from dataset_generator import save_netlist_dataset
from feature_extraction import extract_features
from train import train_delay_predictor
from evaluate import evaluate_and_plot

def run():
    print("=" * 50)
    print("  NetPredict-RTL Pipeline")
    print("=" * 50)
    
    # 1. Generate mapped netlists
    save_netlist_dataset(num_graphs=15)
    
    # 2. Extract topological features
    extract_features()
    
    # 3. Train the XGBoost regressor
    train_delay_predictor()
    
    # 4. Evaluate and plot
    evaluate_and_plot()
    
    print("\n[+] Pipeline Complete! Check results/figures for the scatter plots and feature importances.")

if __name__ == "__main__":
    run()
