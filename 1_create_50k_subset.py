# 1_create_50k_subset.py
import pandas as pd
from sklearn.model_selection import train_test_split

# 1. Load the full training data
print("Loading full dataset...")
df_full = pd.read_csv('multimodal_train.tsv', sep='\t')

# 2. Create a 50,000 sample subset
# This provides the variety needed for the model to generalize
df_subset, _ = train_test_split(
    df_full,
    train_size=50000, 
    shuffle=True,
    stratify=df_full['6_way_label'], # Keeps the mix of fake/real balanced
    random_state=42 
)

# 3. Save the new file
subset_filename = 'fakeddit_subset_50k.tsv'
df_subset.to_csv(subset_filename, sep='\t', index=False)
print(f"Success! Created {subset_filename} with {len(df_subset)} samples.")