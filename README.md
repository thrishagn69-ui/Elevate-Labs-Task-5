# Elevate Labs AI & ML Internship — Task 5
## Decision Trees and Random Forests

### Objective
Learn tree-based models for classification using a Decision Tree Classifier and Random Forest Classifier.

### Dataset
The notebook uses the **Wisconsin Diagnostic Breast Cancer dataset** bundled with scikit-learn. It contains 569 observations and 30 numerical diagnostic features. The target encoding is:
- `0` = malignant
- `1` = benign

When you run the notebook, it exports the dataset to `data/breast_cancer_wisconsin.csv`.

### Tools
- Python
- Pandas
- Scikit-learn
- Matplotlib
- Seaborn

### Work performed
1. Loaded the dataset and checked its shape, target classes, and missing values.
2. Split the data into training and testing sets using a stratified 80:20 split.
3. Trained an unrestricted Decision Tree to illustrate possible overfitting.
4. Trained a depth-controlled Decision Tree using `max_depth=4` and `min_samples_leaf=5`.
5. Visualized the controlled decision tree.
6. Trained a Random Forest with 200 trees and compared model performance.
7. Evaluated the models using accuracy, weighted precision, weighted recall, weighted F1-score, and confusion matrices.
8. Ranked Random Forest feature importances.
9. Evaluated the depth-controlled tree and Random Forest using 5-fold cross-validation on the training set.

### Test results from the reproducible 80:20 split
| Model | Test accuracy |
|---|---:|
| Unrestricted Decision Tree | 91.23% |
| Depth-Controlled Decision Tree | 92.11% |
| Random Forest | 95.61% |

These are results for the selected split and random seed; scores may vary if you change the split or model settings.

### How to run
1. Install packages: `pip install -r requirements.txt`.
2. Open `Task_5_Decision_Trees_Random_Forests.ipynb` in Google Colab or Jupyter.
3. Click **Runtime → Run all** in Colab.
4. The notebook loads the dataset through scikit-learn and creates the CSV file and output CSVs in the working directory.

### Important notes
- The test set is held out from cross-validation.
- Feature importance describes model reliance, not causation.
- This is an educational exercise, not a medical diagnostic system.
