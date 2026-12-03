import sys
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA


# 1. Get the CSV filename from the command line
if len(sys.argv) < 2:
    print("Usage: python pca_2d.py <dataset.csv>")
    sys.exit(1)

file_path = Path(sys.argv[1])

# 2. Load the dataset
data = pd.read_csv(file_path)

print("Original dataset shape:", data.shape)

# 3. Keep numeric columns only
numeric_data = data.select_dtypes(include="number")

if numeric_data.shape[1] < 2:
    print("Error: The dataset must contain at least two numeric columns.")
    sys.exit(1)

# Remove rows where every numeric value is missing
numeric_data = numeric_data.dropna(how="all")

# 4. Fill missing numeric values with each column's mean
imputer = SimpleImputer(strategy="mean")
X = imputer.fit_transform(numeric_data)

# 5. Standardize the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 6. Reduce the dataset to 2 dimensions using PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

# 7. Create a DataFrame with the two principal components
pca_data = pd.DataFrame(
    X_pca,
    columns=["Principal Component 1", "Principal Component 2"]
)

# 8. Save the reduced data
pca_data.to_csv("pca_2d_output.csv", index=False)

# 9. Create and save the scatter plot
plt.figure(figsize=(8, 6))
plt.scatter(
    pca_data["Principal Component 1"],
    pca_data["Principal Component 2"],
    alpha=0.7
)

plt.title("PCA: Dataset Reduced to 2D")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.grid(True)
plt.tight_layout()

plt.savefig("pca_scatter_plot.png", dpi=300)
plt.show()

# 10. Display the explained variance
print("Reduced dataset shape:", pca_data.shape)
print("Explained variance ratio:", pca.explained_variance_ratio_)
print("Total variance retained:", round(pca.explained_variance_ratio_.sum(), 4))
print("Saved: pca_2d_output.csv")
print("Saved: pca_scatter_plot.png")
