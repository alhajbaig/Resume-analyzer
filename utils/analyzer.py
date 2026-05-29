id="odicp5"
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load AI model
model = SentenceTransformer('all-MiniLM-L6-v2')

def calculate_similarity(resume, job_description):

    if not resume or not job_description:
        return 0

    # Convert text into AI embeddings
    embeddings = model.encode([
        resume,
        job_description
    ])

    # Compare embeddings
    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )

    score = similarity[0][0] * 100

    return round(score, 2)
