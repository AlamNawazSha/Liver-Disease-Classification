# Auto-generated module from notebook code cells
# If there are functions/classes you want to expose to the Streamlit app, ensure they are defined here.

# ---- cell 1 ----
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

# ---- cell 2 ----
df=pd.read_csv("/content/project-data (1) (1).csv")

# ---- cell 3 ----
df

# ---- cell 4 ----
df=pd.read_csv("/content/project-data (1) (1).csv",delimiter=";")

# ---- cell 5 ----
df

# ---- cell 6 ----
df.shape

# ---- cell 7 ----
df.columns

# ---- cell 8 ----
df= df.rename(columns={
    "protein   ": "protein",})

# ---- cell 9 ----
df.duplicated().sum()

# ---- cell 10 ----
df.describe()

# ---- cell 11 ----
df.info()

# ---- cell 12 ----
df['protein'] = pd.to_numeric(df['protein'], errors='coerce')

# ---- cell 13 ----
df.info()

# ---- cell 14 ----
df.describe()

# ---- cell 15 ----
df.isnull().sum()

# ---- cell 16 ----
df["albumin"]=df["albumin"].fillna(df["albumin"].mean())
df["alkaline_phosphatase"]=df["alkaline_phosphatase"].fillna(df["alkaline_phosphatase"].mean())
df["alanine_aminotransferase"]=df["alanine_aminotransferase"].fillna(df["alanine_aminotransferase"].mean())
df["cholesterol"]=df["cholesterol"].fillna(df["cholesterol"].mean())
df["protein"]=df["protein"].fillna(df["protein"].mean())

# ---- cell 17 ----
df.isnull().sum()

# ---- cell 18 ----
df

# ---- cell 19 ----
df["category"].value_counts()

# ---- cell 20 ----
df["sex"].value_counts()

# ---- cell 21 ----
df["protein"]

# ---- cell 22 ----
df['category'].value_counts().plot(kind='bar', title="Category Distribution")
plt.show()

# ---- cell 23 ----
plt.hist(df['age'], bins=20, edgecolor='white',color="red")
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

# ---- cell 24 ----
df['sex'].value_counts().plot(kind='bar', title="Sex Distribution")
plt.show()

# ---- cell 25 ----
plt.figure(figsize=(12,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# ---- cell 26 ----
plt.figure(figsize=(8,5))
sns.boxplot(x="category", y="bilirubin", data=df)
plt.title("Bilirubin by Category")
plt.show()

# ---- cell 27 ----
sns.boxplot(x="category",y="alkaline_phosphatase",data=df)
plt.title("alkaline phosphatase by category")
plt.show()

# ---- cell 28 ----
sns.boxplot(x="category",y="alanine_aminotransferase",data=df)
plt.title("alanine aminotransferase by category")
plt.show()

# ---- cell 29 ----
sns.boxplot(x="category",y="aspartate_aminotransferase",data=df)
plt.title("aspartate aminotransferase by category")
plt.show()

# ---- cell 30 ----
sns.boxplot(x="category",y="creatinina",data=df)
plt.title("creatinina by category")
plt.show()

# ---- cell 31 ----
def cap_outliers_iqr(data, column):
    Q1 = data[column].quantile(0.25)
    Q3 = data[column].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    # Winsorization (capping)
    data[column] = np.where(data[column] > upper, upper,
                            np.where(data[column] < lower, lower, data[column]))
    return data

# ---- cell 32 ----
numeric_cols = df.select_dtypes(include=[np.number]).columns
print("Numeric columns:", numeric_cols)

# ---- cell 33 ----
df_capped = df.copy()
for col in numeric_cols:
    df_capped = cap_outliers_iqr(df_capped, col)

# ---- cell 34 ----
plt.figure(figsize=(12,5))

plt.subplot(1,2,1)
sns.boxplot(x=df['bilirubin'])
plt.title("Before Outlier Handling")

plt.subplot(1,2,2)
sns.boxplot(x=df_capped['bilirubin'])
plt.title("After Outlier Capping")

plt.show()

# ---- cell 35 ----
df_capped.to_csv("outlier_cleaned.csv", index=False)

# ---- cell 36 ----
df_clean=pd.read_csv("outlier_cleaned.csv")

# ---- cell 37 ----
df_clean

# ---- cell 38 ----
df_clean.describe()

# ---- cell 39 ----
from sklearn.preprocessing import LabelEncoder

# ---- cell 40 ----
le = LabelEncoder()
df_clean['category'] = le.fit_transform(df_clean['category'])

print("Classes:", le.classes_)

# ---- cell 41 ----
df_clean['sex'] = df_clean['sex'].map({'m': 0, 'f': 1})

# ---- cell 42 ----
df_clean

# ---- cell 43 ----
print(df_clean.dtypes)

# ---- cell 44 ----
scaler = StandardScaler()
scaled_data=scaler.fit_transform(df_clean)

# ---- cell 45 ----
x = df_clean.drop("category", axis=1)
y = df_clean["category"]

# ---- cell 46 ----
x

# ---- cell 47 ----
y

# ---- cell 48 ----
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X_train, X_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42, stratify=y
)

# ---- cell 49 ----
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# ---- cell 50 ----
log_reg = LogisticRegression(multi_class="multinomial", max_iter=1000)
log_reg.fit(X_train, y_train)
y_pred_lr = log_reg.predict(X_test)
print("Logistic Regression Accuracy:", accuracy_score(y_test, y_pred_lr))

# ---- cell 51 ----
from sklearn.ensemble import RandomForestClassifier
rf = RandomForestClassifier(random_state=42)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)
print("Random Forest Accuracy:", accuracy_score(y_test, y_pred_rf))

# ---- cell 52 ----
print("\nClassification Report (Random Forest):\n",
      classification_report(y_test, y_pred_rf, target_names=le.classes_))

# ---- cell 53 ----
plt.figure(figsize=(8,6))
sns.heatmap(confusion_matrix(y_test, y_pred_rf), annot=True, fmt="d", cmap="Blues",
            xticklabels=le.classes_, yticklabels=le.classes_)
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix - Random Forest")
plt.show()

# ---- cell 54 ----
from xgboost import XGBClassifier

xgb = XGBClassifier(eval_metric='mlogloss', use_label_encoder=False, random_state=42)
xgb.fit(X_train, y_train)
y_pred_xgb = xgb.predict(X_test)

print("\nXGBoost Accuracy:", accuracy_score(y_test, y_pred_xgb))
print(classification_report(y_test, y_pred_xgb, target_names=le.classes_))

# ---- cell 55 ----
from lightgbm import LGBMClassifier

lgb = LGBMClassifier(random_state=42)
lgb.fit(X_train, y_train)
y_pred_lgb = lgb.predict(X_test)

print("\nLightGBM Accuracy:", accuracy_score(y_test, y_pred_lgb))
print(classification_report(y_test, y_pred_lgb, target_names=le.classes_))

# ---- cell 56 ----
from sklearn.svm import SVC

svm = SVC(kernel='rbf', probability=True, random_state=42)
svm.fit(X_train, y_train)
y_pred_svm = svm.predict(X_test)

print("\nSVM Accuracy:", accuracy_score(y_test, y_pred_svm))
print(classification_report(y_test, y_pred_svm, target_names=le.classes_))

# ---- cell 57 ----
plt.figure(figsize=(8,6))
sns.heatmap(confusion_matrix(y_test, y_pred_xgb), annot=True, fmt="d",
            xticklabels=le.classes_, yticklabels=le.classes_, cmap="Blues")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix - XGBoost")
plt.show()

# ---- cell 58 ----
from sklearn.tree import DecisionTreeClassifier
dt = DecisionTreeClassifier(random_state=42)
dt.fit(X_train, y_train)


y_pred_dt = dt.predict(X_test)


print("Decision Tree Accuracy:", accuracy_score(y_test, y_pred_dt))
print(classification_report(y_test, y_pred_dt, target_names=le.classes_))

sns.heatmap(confusion_matrix(y_test, y_pred_dt), annot=True, fmt="d",
            xticklabels=le.classes_, yticklabels=le.classes_, cmap="Greens")
plt.title("Decision Tree - Confusion Matrix")
plt.show()

# ---- cell 59 ----
from sklearn.neighbors import KNeighborsClassifier
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)

y_pred_knn = knn.predict(X_test)


print("KNN Accuracy:", accuracy_score(y_test, y_pred_knn))
print(classification_report(y_test, y_pred_knn, target_names=le.classes_))

sns.heatmap(confusion_matrix(y_test, y_pred_knn), annot=True, fmt="d",
            xticklabels=le.classes_, yticklabels=le.classes_, cmap="Blues")
plt.title("KNN - Confusion Matrix")
plt.show()

# ---- cell 60 ----
from sklearn.naive_bayes import GaussianNB

nb = GaussianNB()
nb.fit(X_train, y_train)

y_pred_nb = nb.predict(X_test)

print("Naive Bayes Accuracy:", accuracy_score(y_test, y_pred_nb))
print(classification_report(y_test, y_pred_nb, target_names=le.classes_))

sns.heatmap(confusion_matrix(y_test, y_pred_nb), annot=True, fmt="d",
            xticklabels=le.classes_, yticklabels=le.classes_, cmap="Oranges")
plt.title("Naive Bayes - Confusion Matrix")
plt.show()

# ---- cell 61 ----
import warnings
warnings.filterwarnings("ignore")
warnings.filterwarnings("ignore", category=FutureWarning)
from lightgbm import plot_importance
from sklearn.model_selection import cross_val_score
models = {
    "LightGBM": LGBMClassifier(random_state=42),
    "XGBoost": XGBClassifier(eval_metric="mlogloss", use_label_encoder=False, random_state=42),
    "Random Forest": RandomForestClassifier(random_state=42),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "KNN": KNeighborsClassifier(),
    "Naive Bayes": GaussianNB(),
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "SVM": SVC(kernel="rbf", probability=True, random_state=42)
}

# =====================
# 3. Train, Evaluate, Compare
# =====================
results = {}

for name, model in models.items():
    # Use scaled data where required
    if name in ["KNN", "Naive Bayes", "Logistic Regression", "SVM"]:
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        cv_scores = cross_val_score(model, x, y, cv=5, scoring="accuracy")
    else:
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        cv_scores = cross_val_score(model, x, y, cv=5, scoring="accuracy")

    acc = accuracy_score(y_test, y_pred)
    results[name] = {
        "Accuracy": acc,
        "CV Mean": cv_scores.mean(),
        "Report": classification_report(y_test, y_pred, target_names=le.classes_, output_dict=True),
        "Predictions": y_pred
    }

    print(f"\n=== {name} ===")
    print("Test Accuracy:", acc)
    print("Cross-Validation Accuracy:", cv_scores.mean())
    print(classification_report(y_test, y_pred, target_names=le.classes_))

    # Confusion Matrix
    plt.figure(figsize=(6,4))
    sns.heatmap(confusion_matrix(y_test, y_pred), annot=True, fmt="d", cmap="Blues",
                xticklabels=le.classes_, yticklabels=le.classes_)
    plt.title(f"{name} - Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.show()

# =====================
# 4. Feature Importance (Tree-based Models only)
# =====================
best_model = models["LightGBM"]
best_model.fit(X_train, y_train)

plot_importance(best_model, max_num_features=15, importance_type="gain")
plt.title("LightGBM - Feature Importance")
plt.show()

# =====================
# 5. Summary Table
# =====================
summary = pd.DataFrame({name: {"Accuracy": r["Accuracy"], "CV Mean": r["CV Mean"]}
                        for name, r in results.items()}).T
print("\n=== Final Model Comparison Summary ===")
print(summary.sort_values("Accuracy", ascending=False))

