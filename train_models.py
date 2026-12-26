import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pickle
import os
from expanded_dataset import generate_expanded_data
# import dataset_generation

def train_and_save_models():
    print("Generating data...")
    df = generate_expanded_data()
    df = df.drop_duplicates(subset=['description']).sort_values('description').reset_index(drop=True)

    print("Unique training samples:", len(df))
    base_df = df.drop_duplicates(subset=['base_description'])

    train_base, test_base = train_test_split(
        base_df,
        test_size=0.30,
        random_state=42,
        stratify=base_df['category']
    )

    train_df = df[df['base_description'].isin(
        train_base['base_description']
    )].copy()

    test_df = df[df['base_description'].isin(
        test_base['base_description']
    )].copy()

    print("Training samples:", len(train_df))
    print("Testing samples:", len(test_df))
    train_groups = set(train_df['base_description'])
    test_groups = set(test_df['base_description'])

    overlap = train_groups.intersection(test_groups)

    print("\nUnique Training Base Descriptions:", len(train_groups))
    print("Unique Testing Base Descriptions:", len(test_groups))
    print("Overlapping Base Descriptions:", len(overlap))

    assert len(overlap) == 0, "Data leakage detected!"
    
    print("Training Category Model...")
    cat_pipeline = Pipeline([
        ('tfidf', TfidfVectorizer(stop_words='english', ngram_range=(1, 2))),
        ('clf', LogisticRegression(max_iter=1000, class_weight='balanced', random_state=42))
    ])
    cat_pipeline.fit(train_df['description'], train_df['category'])
    cat_predictions = cat_pipeline.predict(test_df['description'])

    print("\nCategory Model Accuracy:")
    print(accuracy_score(test_df['category'], cat_predictions))

    print("\nCategory Classification Report:")
    print(classification_report(test_df['category'], cat_predictions, zero_division=0))

    print("\nCategory Confusion Matrix:")
    print(confusion_matrix(test_df['category'], cat_predictions))
    
    print("Training Priority Model...")
    pri_pipeline = Pipeline([
        ('tfidf', TfidfVectorizer(stop_words='english')),
        ('clf', LogisticRegression(max_iter=1000, class_weight='balanced', random_state=42))
    ])
    pri_pipeline.fit(train_df['description'], train_df['priority'])
    pri_predictions = pri_pipeline.predict(test_df['description'])

    print("\nPriority Model Accuracy:")
    print(accuracy_score(test_df['priority'], pri_predictions))

    print("\nPriority Classification Report:")
    print(classification_report(test_df['priority'], pri_predictions, zero_division=0))

    print("\nPriority Confusion Matrix:")
    print(confusion_matrix(test_df['priority'], pri_predictions))
    
    os.makedirs('models_experimental', exist_ok=True)

    with open('models_experimental/category_model.pkl', 'wb') as f:
        pickle.dump(cat_pipeline, f)

    with open('models_experimental/priority_model.pkl', 'wb') as f:
        pickle.dump(pri_pipeline, f)

    print("Models saved successfully in 'models_experimental/' directory.")

if __name__ == "__main__":
    train_and_save_models()
