"""
Script to generate embeddings for IBC clauses data.
This creates the numpy file needed for the vector database.
"""
import os
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer

from app.config import DATA_DIR, SENTENCE_MODEL

def generate_ibc_embeddings():
    """Generate embeddings for IBC clauses and save to numpy file."""
    
    # Load the sentence transformer model
    print(f"Loading sentence transformer model: {SENTENCE_MODEL}")
    model = SentenceTransformer(SENTENCE_MODEL)
    
    # Load IBC clauses data
    ibc_csv_path = os.path.join(DATA_DIR, 'sample-ibc-clauses.csv')
    print(f"Loading IBC data from: {ibc_csv_path}")
    
    df = pd.read_csv(ibc_csv_path)
    print(f"Loaded {len(df)} IBC clauses")
    
    # Create embeddings for each clause content
    print("Generating embeddings...")
    contents = df['Content'].tolist()
    embeddings = model.encode(contents, show_progress_bar=True)
    
    # Save embeddings to numpy file
    output_path = os.path.join(DATA_DIR, 'sample-ibc-clauses.npy')
    np.save(output_path, embeddings)
    print(f"Saved embeddings to: {output_path}")
    print(f"Embedding shape: {embeddings.shape}")
    
    return embeddings

if __name__ == "__main__":
    generate_ibc_embeddings()
