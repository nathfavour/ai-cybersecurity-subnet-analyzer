from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import numpy as np
import pandas as pd

class VulnerabilityDetectionModel:
    def __init__(self, data):
        self.data = data
        self.model = RandomForestClassifier()

    def preprocess_data(self):
        # Example preprocessing: fill missing values and encode categorical variables
        self.data.fillna(0, inplace=True)
        self.data = pd.get_dummies(self.data)

    def train(self):
        X = self.data.drop('vulnerability_label', axis=1)
        y = self.data['vulnerability_label']
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        self.model.fit(X_train, y_train)
        predictions = self.model.predict(X_test)
        accuracy = accuracy_score(y_test, predictions)
        return accuracy

    def predict(self, new_data):
        new_data = pd.get_dummies(new_data)
        return self.model.predict(new_data)