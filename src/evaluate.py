import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import r2_score

def evaluate_and_plot():
    results_path = "results/reports/test_predictions.csv"
    if not os.path.exists(results_path):
        raise FileNotFoundError("Prediction results not found. Run train.py first.")
        
    df = pd.read_csv(results_path)
    
    y_true = df['True_Delay']
    y_pred = df['Predicted_Delay']
    
    r2 = r2_score(y_true, y_pred)
    
    # 1. Scatter Plot
    plt.figure(figsize=(8, 8))
    sns.scatterplot(x=y_true, y=y_pred, alpha=0.3, color='blue', edgecolor=None)
    
    # Perfect prediction line
    min_val = min(y_true.min(), y_pred.min())
    max_val = max(y_true.max(), y_pred.max())
    plt.plot([min_val, max_val], [min_val, max_val], 'r--', lw=2)
    
    plt.title(f"Pre-Routing Delay Prediction (R² = {r2:.3f})")
    plt.xlabel("True Post-Routing Delay (ns)")
    plt.ylabel("Predicted Delay (ns)")
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig("results/figures/prediction_scatter.png", dpi=200)
    plt.close()
    
    # 2. Residual Distribution
    residuals = y_pred - y_true
    plt.figure(figsize=(8, 5))
    sns.histplot(residuals, kde=True, color='purple', bins=50)
    plt.axvline(x=0, color='r', linestyle='--')
    plt.title("Residual Distribution (Predicted - True)")
    plt.xlabel("Delay Error (ns)")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig("results/figures/residual_distribution.png", dpi=200)
    plt.close()
    
    print("[+] Evaluation plots saved to results/figures/")

if __name__ == "__main__":
    evaluate_and_plot()
