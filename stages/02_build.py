import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os

def process_data():
    os.makedirs("brick", exist_ok=True)
    
    # Process OFFSIDES
    print("Reading OFFSIDES...")
    off_df = pd.read_csv("download/OFFSIDES.csv.xz", compression="xz", low_memory=False)
    off_df = off_df.rename(columns={
        "drug_rxnorn_id": "drug_1_rxnorm_id",
        "drug_concept_name": "drug_1_concept_name"
    })
    off_df["source"] = "OFFSIDES"
    off_df["drug_2_rxnorm_id"] = None
    off_df["drug_2_concept_name"] = None
    
    # Process TWOSIDES
    print("Reading TWOSIDES...")
    two_df = pd.read_csv("download/TWOSIDES.csv.xz", compression="xz", low_memory=False)
    two_df = two_df.rename(columns={
        "drug_1_rxnorn_id": "drug_1_rxnorm_id"
    })
    two_df["source"] = "TWOSIDES"
    
    # Combine
    print("Combining...")
    cols = [
        "source", 
        "drug_1_rxnorm_id", "drug_1_concept_name",
        "drug_2_rxnorm_id", "drug_2_concept_name",
        "condition_meddra_id", "condition_concept_name",
        "A", "B", "C", "D", "PRR", "PRR_error", "mean_reporting_frequency"
    ]
    
    combined_df = pd.concat([off_df[cols], two_df[cols]], ignore_index=True)
    
    # Convert types safely
    print("Converting types...")
    int_cols = ["drug_1_rxnorm_id", "drug_2_rxnorm_id", "condition_meddra_id", "A", "B", "C", "D"]
    for col in int_cols:
        combined_df[col] = pd.to_numeric(combined_df[col], errors='coerce').astype("Int64")

    # Drop rows with invalid drug_1_rxnorm_id
    combined_df = combined_df.dropna(subset=["drug_1_rxnorm_id"])
    
    output_path = "brick/data.parquet"
    print(f"Writing to {output_path}...")
    combined_df.to_parquet(output_path, index=False)
    print("Done.")

if __name__ == "__main__":
    process_data()
