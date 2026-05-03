# 1_create_subset.py
import pandas as pd
from sklearn.model_selection import train_test_split

try:
    # Load the full training data you placed in the folder
    df_full = pd.read_csv('multimodal_train.tsv', sep='\t')

    # Create a stratified subset of 10,000 samples
    # Stratifying ensures the balance between real and fake news is preserved
    df_subset, _ = train_test_split(
        df_full,
        train_size=10000,
        shuffle=True,
        stratify=df_full['6_way_label'] 
    )

    # Save the new, smaller dataframe to a file
    subset_filename = 'fakeddit_subset_10k.tsv'
    df_subset.to_csv(subset_filename, sep='\t', index=False)

    print(f"Successfully created a subset with {len(df_subset)} samples.")
    print(f"Saved to '{subset_filename}'. You can now proceed to the next step.")

except FileNotFoundError:
    print("Error: 'multimodal_train.tsv' not found in the project folder.")
    print("Please make sure the file is in the same directory as this script.")