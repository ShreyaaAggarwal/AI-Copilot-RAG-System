# This file will be created by the user during Phase 1 (Bonus).
# It will contain the 3D Embedding Visualization logic.
import os
import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

def visualize_embeddings():
    DB_DIR = "data/chroma_db"
    print("Loading embeddings...")
    embeddings = OllamaEmbeddings(model="gemma2:2b")
    vectorstore = Chroma(persist_directory=DB_DIR, embedding_function=embeddings)
    data = vectorstore.get(include=["embeddings", "documents"])

    if not data['embeddings']:
        print("Upload a PDF first!"); return

    emb_array = np.array(data['embeddings'])
    pca = PCA(n_components=3)
    emb_3d = pca.fit_transform(emb_array)

    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection='3d')
    ax.scatter(emb_3d[:,0], emb_3d[:,1], emb_3d[:,2], c=np.arange(len(emb_3d)), cmap='viridis')
    plt.title("3D Map of your PDF Chunks")
    plt.show()

if __name__ == "__main__":
    visualize_embeddings()
