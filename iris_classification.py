from sklearn.datasets import load_iris
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report

iris = load_iris()
X = iris.data
Y = iris.target

X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.5, random_state=42)
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, Y_train)

Y_pred = knn.predict(X_test)

print("Accuracy:", accuracy_score(Y_test, Y_pred))

print("Classification Report:\n", classification_report(Y_test, Y_pred))

data = pd.DataFrame(data=iris.data, columns=iris.feature_names)
df = data.copy()
df['species'] = pd.Categorical.from_codes(iris.target, iris.target_names)
sns.pairplot(df, hue='species')
plt.show()