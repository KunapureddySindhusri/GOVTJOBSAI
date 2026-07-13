import os
import json
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
knowledge_folder = os.path.join(BASE_DIR, "knowledge")

def get_fresh_documents():
    documents_store = []
    
    # Check if knowledge folder exists
    if not os.path.exists(knowledge_folder):
        return []
        
    # Loop through every file inside the knowledge directory
    for file_name in os.listdir(knowledge_folder):
        if file_name.endswith(".json"):
            file_path = os.path.join(knowledge_folder, file_name)
            
            if os.path.getsize(file_path) == 0:
                continue
                
            with open(file_path, "r", encoding="utf-8") as f:
                try:
                    data_content = json.load(f)
                    
                    # Convert single dictionary to list to keep unified parsing loop
                    if isinstance(data_content, dict):
                        data_list = [data_content]
                    elif isinstance(data_content, list):
                        data_list = data_content
                    else:
                        continue
                        
                    for data in data_list:
                        exam = data.get("exam", "Recruitment Exam").upper()
                        
                        # Flat string formatting block matching all internal raw tokens
                        searchable_dump = f"Exam: {exam}. " + " ".join([f"{k}: {v}" for k, v in data.items() if isinstance(v, str)])
                        if "eligibility" in data and isinstance(data["eligibility"], dict):
                            searchable_dump += " Eligibility: " + " ".join([f"{k}: {v}" for k, v in data["eligibility"].items()])
                        
                        # Store the complete raw dictionary data structure without stripping anything
                        payload = {"exam": exam.lower(), "raw_data": data, "text": searchable_dump}
                        documents_store.append(payload)
                        
                except Exception as e:
                    print(f"Error parsing file {file_name}: {e}")
                    
    return documents_store

def offline_search(query, top_k=1):
    docs = get_fresh_documents()
    if not docs: return []
    raw_texts = [d["text"] for d in docs]
    embeddings = np.array(model.encode(raw_texts))
    
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings.astype("float32"))
    
    query_vector = model.encode([query])
    distances, indices = index.search(np.array(query_vector).astype("float32"), top_k)
    
    results = []
    for idx in indices[0]:
        if idx != -1 and idx < len(docs):
            results.append(docs[idx])
    return results