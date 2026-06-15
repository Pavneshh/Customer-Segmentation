"""
train_model.py
==============
Trains KMeans clustering on Mall Customers dataset,
saves the model to models/ and the labeled dataset to reports/.

Run from project root:
    python notebooks/train_model.py
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import joblib
import warnings

warnings.filterwarnings("ignore")

# ── Paths ──────────────────────────────────────────────
BASE_DIR   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH  = os.path.join(BASE_DIR, "data", "Mall_Customers.csv")
MODEL_DIR  = os.path.join(BASE_DIR, "models")
REPORT_DIR = os.path.join(BASE_DIR, "reports")
IMAGE_DIR  = os.path.join(BASE_DIR, "images")

for d in [MODEL_DIR, REPORT_DIR, IMAGE_DIR]:
    os.makedirs(d, exist_ok=True)

# ── Cluster persona labels (business layer) ────────────
PERSONA_MAP = {
    0: "💼 Middle-Ground Regulars",
    1: "🏆 Premium Buyers",
    2: "🔥 Aspirational Spenders",
    3: "💰 Cautious High-Earners",
    4: "📦 Budget Shoppers",
}

def load_and_clean(path: str) -> pd.DataFrame:
    """Load CSV, basic validation, and clean column names."""
    df = pd.read_csv(path)
    print(f"✅ Loaded {len(df)} rows · {df.shape[1]} columns")
    print(df.dtypes)
    print("\nMissing values:\n", df.isnull().sum())
    df.dropna(inplace=True)
    return df


def scale_features(df: pd.DataFrame, features: list) -> tuple:
    """Standardise features for clustering. Returns (scaler, X_scaled)."""
    scaler = StandardScaler()
    X = df[features].values
    X_scaled = scaler.fit_transform(X)
    return scaler, X_scaled


def find_optimal_k(X_scaled: np.ndarray, k_range: range) -> None:
    """Elbow + Silhouette plots to choose best k."""
    inertias, silhouettes = [], []

    for k in k_range:
        km = KMeans(n_clusters=k, random_state=42, n_init=10)
        km.fit(X_scaled)
        inertias.append(km.inertia_)
        silhouettes.append(silhouette_score(X_scaled, km.labels_))

    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    fig.patch.set_facecolor("#0f1117")

    for ax in axes:
        ax.set_facecolor("#161b27")
        ax.tick_params(colors="#94a3b8")
        for spine in ax.spines.values():
            spine.set_edgecolor("#1e2d3d")

    axes[0].plot(k_range, inertias, "o-", color="#38bdf8", linewidth=2)
    axes[0].set_title("Elbow Method", color="#f1f5f9", fontsize=13)
    axes[0].set_xlabel("Number of Clusters (k)", color="#94a3b8")
    axes[0].set_ylabel("Inertia", color="#94a3b8")

    axes[1].plot(k_range, silhouettes, "o-", color="#a78bfa", linewidth=2)
    axes[1].set_title("Silhouette Score", color="#f1f5f9", fontsize=13)
    axes[1].set_xlabel("Number of Clusters (k)", color="#94a3b8")
    axes[1].set_ylabel("Score", color="#94a3b8")

    plt.tight_layout()
    out = os.path.join(IMAGE_DIR, "elbow_silhouette.png")
    plt.savefig(out, dpi=150, bbox_inches="tight")
    print(f"📊 Saved elbow/silhouette chart → {out}")
    plt.close()


def train_kmeans(X_scaled: np.ndarray, n_clusters: int = 5) -> KMeans:
    """Fit KMeans with best k."""
    km = KMeans(n_clusters=n_clusters, random_state=42, n_init=10, max_iter=300)
    km.fit(X_scaled)
    score = silhouette_score(X_scaled, km.labels_)
    print(f"\n✅ KMeans trained · k={n_clusters} · silhouette={score:.4f}")
    return km


def assign_consistent_cluster_ids(df: pd.DataFrame, km: KMeans, features: list) -> pd.DataFrame:
    """
    Re-label raw KMeans cluster IDs to match our fixed persona mapping
    (Persona 1 = high income + high spending, etc.) so colors stay consistent
    across different runs.
    """
    cluster_summary = (
        df.groupby("Cluster")[features].mean()
    )

    # Sort cluster centers by income desc then spending desc
    income_col  = features[0]   # Annual Income (k$)
    spending_col = features[1]  # Spending Score (1-100)

    income_median  = cluster_summary[income_col].median()
    spending_median = cluster_summary[spending_col].median()

    def assign_persona(row):
        inc_high  = row[income_col]  >= income_median
        spd_high  = row[spending_col] >= spending_median
        if inc_high and spd_high:
            return 1    # Premium Buyers
        elif not inc_high and spd_high:
            return 2    # Aspirational Spenders
        elif inc_high and not spd_high:
            return 3    # Cautious High-Earners
        elif not inc_high and not spd_high:
            return 4    # Budget Shoppers
        return 0        # Middle-Ground (fallback)

    remap = {int(idx): assign_persona(row) for idx, row in cluster_summary.iterrows()}

    # Resolve collisions: if two raw clusters map to same persona, keep one, reassign others to 0
    seen = {}
    for raw, new in remap.items():
        if new in seen.values():
            remap[raw] = 0
        seen[raw] = remap[raw]

    df["Cluster"] = df["Cluster"].map(remap)
    return df


def main():
    print("=" * 55)
    print("  Customer Segmentation — Model Training Pipeline")
    print("=" * 55)

    # 1. Load
    df = load_and_clean(DATA_PATH)

    # 2. Features for clustering
    features = ["Annual Income (k$)", "Spending Score (1-100)", "Age"]

    # 3. Scale
    scaler, X_scaled = scale_features(df, features)

    # 4. Elbow + silhouette
    find_optimal_k(X_scaled, k_range=range(2, 11))

    # 5. Train with k=5
    km = train_kmeans(X_scaled, n_clusters=5)

    # 6. Assign clusters
    df["Cluster"] = km.labels_
    df = assign_consistent_cluster_ids(df, km, features)

    # 7. Map to persona names
    df["Customer Type"] = df["Cluster"].map(PERSONA_MAP)

    # 8. Cluster summary
    print("\n── Cluster Summary ──")
    summary = df.groupby(["Cluster", "Customer Type"])[features].mean().round(2)
    summary["Count"] = df.groupby("Cluster")["CustomerID"].count().values
    print(summary.to_string())

    # 9. Save model + scaler
    joblib.dump(km,     os.path.join(MODEL_DIR, "kmeans_model.pkl"))
    joblib.dump(scaler, os.path.join(MODEL_DIR, "scaler.pkl"))
    print(f"\n✅ Model  saved → {MODEL_DIR}/kmeans_model.pkl")
    print(f"✅ Scaler saved → {MODEL_DIR}/scaler.pkl")

    # 10. Save labeled dataset
    out_csv = os.path.join(REPORT_DIR, "customer_segments.csv")
    df.to_csv(out_csv, index=False)
    print(f"✅ Report saved → {out_csv}")

    # 11. Cluster plot
    _plot_clusters(df)

    print("\n🎉 Pipeline complete!")


def _plot_clusters(df: pd.DataFrame):
    """Save a quick 2D cluster scatter."""
    colors = {0: "#f59e0b", 1: "#38bdf8", 2: "#a78bfa", 3: "#34d399", 4: "#f87171"}
    fig, ax = plt.subplots(figsize=(8, 5))
    fig.patch.set_facecolor("#0f1117")
    ax.set_facecolor("#161b27")
    ax.tick_params(colors="#94a3b8")
    for spine in ax.spines.values():
        spine.set_edgecolor("#1e2d3d")

    for cluster_id, group in df.groupby("Cluster"):
        ax.scatter(
            group["Annual Income (k$)"],
            group["Spending Score (1-100)"],
            c=colors.get(cluster_id, "#ffffff"),
            label=group["Customer Type"].iloc[0],
            alpha=0.75,
            s=45,
            edgecolors="none",
        )

    ax.set_title("Customer Segments — Income vs Spending", color="#f1f5f9", fontsize=13)
    ax.set_xlabel("Annual Income (k$)", color="#94a3b8")
    ax.set_ylabel("Spending Score (1-100)", color="#94a3b8")
    ax.legend(fontsize=8, facecolor="#1e2d3d", labelcolor="#94a3b8", framealpha=0.9)

    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "images", "cluster_plot.png")
    plt.savefig(out, dpi=150, bbox_inches="tight")
    print(f"📊 Cluster plot saved → {out}")
    plt.close()


if __name__ == "__main__":
    main()