import os
import numpy as np
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from xgboost import XGBRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

def train_delay_predictor(features_path="data/processed/features.csv", model_output="models/xgboost_delay.pkl"):
    if not os.path.exists(features_path):
        raise FileNotFoundError(f"Features not found at {features_path}. Run feature_extraction.py first.")
        
    print("[*] Loading features dataset...")
    df = pd.read_csv(features_path)
    
    # Target variable
    y = df['target_delay_ns']
    # Features
    X = df.drop(columns=['target_delay_ns'])
    
    print("[*] Splitting dataset into train/test...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("[*] Training XGBoost Regressor for Delay Estimation...")
    model = XGBRegressor(n_estimators=300, learning_rate=0.05, max_depth=7, random_state=42, n_jobs=-1)
    
    model.fit(X_train, y_train)
    
    print("[*] Evaluating Model...")
    y_pred = model.predict(X_test)
    
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print("-" * 30)
    print("      Model Performance      ")
    print("-" * 30)
    print(f"R-squared (R2) : {r2:.4f}")
    print(f"RMSE           : {rmse:.4f} ns")
    print(f"MAE            : {mae:.4f} ns")
    print("-" * 30)
    
    # Save Model
    os.makedirs(os.path.dirname(model_output), exist_ok=True)
    joblib.dump(model, model_output)
    print(f"[+] Model saved to {model_output}")
    
    # Save predictions for external evaluation plotting
    results_df = pd.DataFrame({'True_Delay': y_test, 'Predicted_Delay': y_pred})
    os.makedirs("results/reports", exist_ok=True)
    results_df.to_csv("results/reports/test_predictions.csv", index=False)
    
    # Feature Importance
    _plot_feature_importance(model, X.columns)
    
    return r2, rmse, mae

def _plot_feature_importance(model, feature_names):
    importances = model.feature_importances_
    df_imp = pd.DataFrame({"Feature": feature_names, "Importance": importances}).sort_values(by="Importance", ascending=False)
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x="Importance", y="Feature", data=df_imp, palette="magma")
    plt.title("NetPredict-RTL: XGBoost Feature Importance")
    plt.tight_layout()
    os.makedirs("results/figures", exist_ok=True)
    plt.savefig("results/figures/feature_importance.png")
    plt.close()

if __name__ == "__main__":
    import numpy as np # Needed for sqrt above
    train_delay_predictor()
