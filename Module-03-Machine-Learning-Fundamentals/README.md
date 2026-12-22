# Module 03 – Machine Learning Fundamentals

## Project: Student Score Prediction Using Linear Regression

### About the Project
This project demonstrates a basic Machine Learning workflow using Python and Scikit-learn.

The system predicts a student's exam score based on the number of hours studied using a Linear Regression algorithm.

### Objectives
- Understand the basic Machine Learning workflow.
- Explore a dataset using Pandas.
- Split data into training and testing sets.
- Train a Linear Regression model.
- Evaluate model performance.
- Make predictions using the trained model.
- Visualize results.
- Save and load a trained model.

### Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Joblib

### Project Structure
```text
Module-03-Machine-Learning-Fundamentals/
├── datasets/
│   └── student_scores.csv
├── programs/
│   ├── 01_dataset_exploration.py
│   ├── 02_train_test_split.py
│   ├── 03_train_model.py
│   ├── 04_model_evaluation.py
│   ├── 05_make_predictions.py
│   ├── 06_visualize_model.py
│   ├── 07_save_model.py
│   └── 08_load_saved_model.py
├── charts/
│   └── student_score_prediction.png
├── models/
│   └── student_score_model.pkl
├── notes/
│   └── learning_notes.md
└── README.md
```

### Model Evaluation Results

| Metric | Result |
|---|---:|
| MAE | 2.00 |
| MSE | 4.36 |
| RMSE | 2.09 |
| R² Score | 0.99 |

*Results are based on a small sample dataset and should not be interpreted as guaranteed real-world model performance.*

### How to Run

1. Clone the repository.
2. Install the required libraries:
   ```bash
   pip install pandas numpy scikit-learn matplotlib joblib
   ```
3. Navigate to the programs folder:
   ```bash
   cd Module-03-Machine-Learning-Fundamentals/programs
   ```
4. Run any Python program:
   ```bash
   python 03_train_model.py
   ```

### Conclusion
Successfully implemented a Student Score Prediction model using Linear Regression and learned the fundamentals of Machine Learning, including training, testing, evaluation, prediction, visualization, and model persistence.
