# Resume Screening System using PySpark & Databricks

## Overview

I built this project to learn how machine learning workflows are handled in a distributed environment using PySpark and Databricks.

The idea behind the project is simple: given a candidate's profile containing information such as skills, education, experience, projects, internships, and certifications, the model predicts whether the candidate is likely to be shortlisted.

The main goal was not to create a production-ready hiring system, but to gain hands-on experience with PySpark DataFrames, feature engineering, MLlib, and Databricks.

---

## Dataset

Since publicly available resume datasets with hiring decisions are difficult to find, I generated a synthetic dataset that simulates candidate profiles for different technical roles.

Each candidate record contains:

* Candidate ID
* Role
* Experience
* Education
* CGPA
* Skills
* Projects
* Internships
* Certification
* Selection Status

The dataset generation script is included in this repository.

---

## What I Learned

While building this project, I worked with:

* PySpark DataFrames
* Data preprocessing
* Handling missing values
* StringIndexer
* Tokenizer
* CountVectorizer
* VectorAssembler
* Logistic Regression
* Random Forest
* Model evaluation using MLlib
* Databricks notebooks and visualizations

One interesting observation was that different models behaved very differently on the same dataset. Random Forest struggled with the generated data, while Logistic Regression produced more balanced predictions and better overall performance.

---

## Project Workflow

1. Load dataset into Databricks.
2. Check and handle missing values.
3. Encode categorical columns using StringIndexer.
4. Convert skill text into numerical features using Tokenizer and CountVectorizer.
5. Combine all features using VectorAssembler.
6. Split data into training and testing sets.
7. Train machine learning models.
8. Evaluate model performance.
9. Compare results and analyze predictions.

---

## Models Tested

### Random Forest Classifier

Used as the initial baseline model.

### Logistic Regression

Performed better on this dataset and was selected as the final model.

---

## Results

Final Logistic Regression Performance:

* Accuracy: 72.66%
* F1 Score: 71.71%
* Precision: 72.94%
* Recall: 72.66%

Confusion matrix analysis showed that Logistic Regression produced significantly more balanced predictions compared to Random Forest.

---

## Visualizations

The notebook includes visual analysis such as:

* Selected vs Rejected Candidate
![Selection Distribution](SS/0_1.png)

* Candidate Distribution by Role
![Role Distribution](SS/Role.png)

* Average Experience by Selection Status
![Experience Analysis](SS/ExpvsSelection.png)
* Average CGPA by Selection Status
![CGPA Analysis](SS/cgpa.png)

---

## Tech Stack

* Python
* PySpark
* Databricks
* MLlib
* Pandas

---

## Repository Structure

```text
resume-screening-pyspark/
│
├── generate_dataset.py
├── resume_dataset.csv
├── resume_screening_pyspark.ipynb
├── requirements.txt
└── README.md
```

---


---
# Results Comparision
</br>
### Logistic Regression Results

![Logistic Regression](screenshots/lr.png)

### Random Forest Results

![Random Forest](screenshots/rf.png)
## Author

Dipanjan Hazra

This project was built as part of my learning journey in PySpark, Databricks, and machine learning.
