import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# Sample dataset (replace this with your own dataset)
data = {
    'Outlook': ['Sunny', 'Sunny', 'Overcast', 'Rainy', 'Rainy', 'Rainy', 'Overcast', 'Sunny', 'Sunny', 'Rainy'],
    'Temperature': ['Hot', 'Hot', 'Hot', 'Mild', 'Cool', 'Cool', 'Cool', 'Mild', 'Cool', 'Mild'],
    'Humidity': ['High', 'High', 'High', 'High', 'Normal', 'Normal', 'Normal', 'High', 'Normal', 'Normal'],
    'Windy': ['False', 'True', 'False', 'False', 'False', 'True', 'True', 'False', 'False', 'True'],
    'PlayTennis': ['No', 'No', 'Yes', 'Yes', 'Yes', 'No', 'Yes', 'No', 'Yes', 'No']
}

df = pd.DataFrame(data)

# Convert categorical variables to numerical
df_encoded = pd.get_dummies(df, drop_first=True)

# Define features and target variable
features = df_encoded.columns.difference(['PlayTennis_Yes']).tolist()
target = 'PlayTennis_Yes'  # Change this to the appropriate column name after one-hot encoding

# Split the data into training and testing sets
train_data, test_data = train_test_split(df_encoded, test_size=0.2, random_state=42)

# Instantiate and train the Decision Tree model
dt_model = DecisionTreeClassifier(random_state=42)
dt_model.fit(train_data[features], train_data[target])

# Evaluate accuracy on the testing set
predictions = dt_model.predict(test_data[features])
accuracy = accuracy_score(test_data[target], predictions)
print(f"Accuracy: {accuracy * 100:.2f}%")

# Visualize the decision tree
plt.figure(figsize=(12, 8))
plot_tree(dt_model, feature_names=features, class_names=['No', 'Yes'], filled=True, rounded=True, fontsize=10)
plt.show()
