import pandas as pd
import numpy as np
import pickle
import os
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, RandomizedSearchCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import shap
import warnings

# Suppress warnings
warnings.filterwarnings('ignore')

# Create directories if they don't exist
if not os.path.exists('static'):
    os.makedirs('static')

# 1. Dataset Generation
def generate_dataset(n_samples=2000):
    np.random.seed(42)
    
    data = {
        'age': np.random.randint(18, 80, n_samples),
        'gender': np.random.choice(['Male', 'Female'], n_samples),
        'hemoglobin': np.random.normal(13, 1.5, n_samples),
        'ferritin': np.random.normal(100, 50, n_samples),
        'RBC': np.random.normal(4.5, 0.5, n_samples),
        'WBC': np.random.normal(7000, 2000, n_samples),
        'MCV': np.random.normal(90, 5, n_samples),
        'TSH': np.random.normal(2.5, 1.5, n_samples),
        'T3': np.random.normal(1.2, 0.3, n_samples),
        'T4': np.random.normal(8.0, 1.5, n_samples),
        'vitamin_B12': np.random.normal(400, 150, n_samples),
        'sleep_hours': np.random.normal(7, 1.5, n_samples),
        'diet_score': np.random.randint(1, 11, n_samples), # 1-10 scale
        'symptom_fatigue': np.random.choice([0, 1], n_samples),
        'symptom_dizziness': np.random.choice([0, 1], n_samples),
        'symptom_hair_loss': np.random.choice([0, 1], n_samples),
        'symptom_weight_change': np.random.choice([0, 1], n_samples),
    }
    
    df = pd.DataFrame(data)
    
    # Introduce correlations for diseases
    conditions = []
    for i in range(n_samples):
        # Normal
        condition = 'Normal'
        
        # Iron Deficiency: Low Hemoglobin, Low Ferritin, Low MCV
        if df.loc[i, 'hemoglobin'] < 12 and df.loc[i, 'ferritin'] < 30:
            condition = 'Iron Deficiency'
            df.loc[i, 'symptom_fatigue'] = 1
            df.loc[i, 'symptom_dizziness'] = 1
            
        # Vitamin B12 Deficiency: Low B12, High MCV
        elif df.loc[i, 'vitamin_B12'] < 200:
            condition = 'Vitamin B12 Deficiency'
            df.loc[i, 'MCV'] += 10 # Macrocytic
            df.loc[i, 'symptom_fatigue'] = 1
            df.loc[i, 'symptom_dizziness'] = 1

        # Thyroid Disorder: Abnormal TSH
        elif df.loc[i, 'TSH'] > 5.0 or df.loc[i, 'TSH'] < 0.4:
            condition = 'Thyroid Disorder'
            df.loc[i, 'symptom_weight_change'] = 1
            df.loc[i, 'symptom_hair_loss'] = 1
            
        conditions.append(condition)
        
    df['condition'] = conditions
    
    # Clip values to realistic ranges
    df['hemoglobin'] = df['hemoglobin'].clip(5, 20)
    df['ferritin'] = df['ferritin'].clip(5, 500)
    df['vitamin_B12'] = df['vitamin_B12'].clip(50, 1500)
    df['TSH'] = df['TSH'].clip(0.01, 20)
    
    return df

print("Generating dataset...")
df = generate_dataset()
print("Dataset generated.")

# Save dataset summary
with open('static/dataset_summary.txt', 'w') as f:
    f.write(str(df.describe()))
    f.write("\n\nClass Distribution:\n")
    f.write(str(df['condition'].value_counts()))

# 2. Preprocessing
print("Preprocessing data...")

# Encode Categorical Variables
le_gender = LabelEncoder()
df['gender'] = le_gender.fit_transform(df['gender'])

le_condition = LabelEncoder()
df['condition'] = le_condition.fit_transform(df['condition'])

# Feature Selection
X = df.drop('condition', axis=1)
y = df['condition']

# Normalize Numeric Features
scaler = StandardScaler()
numeric_features = ['age', 'hemoglobin', 'ferritin', 'RBC', 'WBC', 'MCV', 'TSH', 'T3', 'T4', 'vitamin_B12', 'sleep_hours', 'diet_score']
X[numeric_features] = scaler.fit_transform(X[numeric_features])

# Correlation Heatmap
plt.figure(figsize=(12, 10))
sns.heatmap(df.corr(), annot=True, fmt='.2f', cmap='coolwarm')
plt.title('Feature Correlation Heatmap')
plt.savefig('static/correlation_heatmap.png')
plt.close()

# Split Data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Model Training
print("Training model...")

# RandomForest Classifier
rf = RandomForestClassifier(random_state=42)

# Hyperparameter Tuning
param_dist = {
    'n_estimators': [100, 200, 300],
    'max_depth': [None, 10, 20, 30],
    'min_samples_split': [2, 5, 10],
    'min_samples_leaf': [1, 2, 4]
}

random_search = RandomizedSearchCV(rf, param_distributions=param_dist, n_iter=10, cv=3, random_state=42, n_jobs=-1)
random_search.fit(X_train, y_train)

best_model = random_search.best_estimator_
print(f"Best Parameters: {random_search.best_params_}")

# Evaluation
y_pred = best_model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {accuracy:.4f}")

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=le_condition.classes_, yticklabels=le_condition.classes_)
plt.title('Confusion Matrix')
plt.ylabel('True Label')
plt.xlabel('Predicted Label')
plt.savefig('static/confusion_matrix.png')
plt.close()

# Feature Importance
importances = best_model.feature_importances_
indices = np.argsort(importances)[::-1]
feature_names = X.columns

plt.figure(figsize=(10, 6))
plt.title("Feature Importances")
plt.bar(range(X.shape[1]), importances[indices], align="center")
plt.xticks(range(X.shape[1]), feature_names[indices], rotation=90)
plt.tight_layout()
plt.savefig('static/feature_importance.png')
plt.close()

# 4. Explainability (SHAP)
print("Generating SHAP plots...")
explainer = shap.TreeExplainer(best_model)
shap_values = explainer.shap_values(X_test)

# Summary Plot (for the first class as an example, or overall)
# For multi-class, shap_values is a list of arrays
plt.figure()
shap.summary_plot(shap_values, X_test, plot_type="bar", show=False)
plt.savefig('static/shap_summary.png', bbox_inches='tight')
plt.close()

# 5. Save Artifacts
print("Saving artifacts...")
with open('model.pkl', 'wb') as f:
    pickle.dump(best_model, f)

with open('label_encoder.pkl', 'wb') as f:
    pickle.dump({'gender': le_gender, 'condition': le_condition}, f)
    
with open('scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)

print("Training complete. Artifacts saved.")
