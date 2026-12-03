# PCA 2D Visualization

## Project Overview
This project demonstrates how to reduce a numeric dataset to two dimensions using Principal Component Analysis (PCA). The reduced data is visualized as a scatter plot and saved as a PNG image.

PCA is a dimensionality reduction technique that transforms original features into a smaller set of principal components while retaining as much data variation as possible.

## Objectives
- Load a numeric dataset from a CSV file.
- Select numeric columns for analysis.
- Handle missing values.
- Standardize the features.
- Reduce the dataset to two dimensions using PCA.
- Save the reduced data and scatter plot.
- Display the explained variance retained by the two components.

## Technologies Used
- Python
- Pandas
- Scikit-learn
- Matplotlib

## Project Structure

```text
PCA-2D-Visualization/
├── pca_2d.py
├── numeric_dataset.csv
├── pca_2d_output.csv
├── pca_scatter_plot.png
└── README.md
```

## How It Works
1. Load the dataset from a CSV file.
2. Select columns containing numeric data.
3. Remove rows where all numeric values are missing.
4. Fill missing numeric values using the column mean.
5. Standardize the features using `StandardScaler`.
6. Apply PCA with two principal components.
7. Save the transformed data to `pca_2d_output.csv`.
8. Create and save a scatter plot as `pca_scatter_plot.png`.
9. Display the explained variance ratio and total variance retained.

## Installation

Install the required libraries:

```bash
pip install pandas scikit-learn matplotlib
```

## How to Run

Place your numeric CSV dataset in the project folder. The example filename used below is `numeric_dataset.csv`.

Run the script:

```bash
python pca_2d.py numeric_dataset.csv
```

If your dataset has a different filename, replace `numeric_dataset.csv` with its actual name.

## Output
The program generates:

- **`pca_2d_output.csv`** — the dataset transformed into two principal components.
- **`pca_scatter_plot.png`** — a scatter plot of the two principal components.

The terminal also displays the original and reduced dataset shapes, explained variance ratio, and total variance retained.

## Conclusion
This project uses PCA to reduce a numeric dataset to two dimensions and visualize it with a scatter plot. Dimensionality reduction can make high-dimensional data easier to visualize and analyze.
