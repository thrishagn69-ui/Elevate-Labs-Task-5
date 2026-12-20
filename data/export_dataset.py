"""Export the Wisconsin Diagnostic Breast Cancer dataset bundled with scikit-learn."""
from pathlib import Path
from sklearn.datasets import load_breast_cancer


def main() -> None:
    dataset = load_breast_cancer(as_frame=True)
    df = dataset.frame.rename(columns={"target": "diagnosis"})
    output_path = Path(__file__).with_name("breast_cancer_wisconsin.csv")
    df.to_csv(output_path, index=False)
    print(f"Saved {len(df)} rows and {len(df.columns)} columns to {output_path}")


if __name__ == "__main__":
    main()
