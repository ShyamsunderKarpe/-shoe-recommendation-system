import pandas as pd
import numpy as np
from surprise import Dataset, Reader, SVD
from surprise.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load datasets
users = pd.read_csv("../data/sample_user_profiles.csv")
shoes = pd.read_csv("../data/sample_shoe_catalog.csv")
interactions = pd.read_csv("../data/sample_user_interactions.csv")

# Map action_type to ratings (for collaborative filtering)
rating_map = {"view": 1, "wishlist": 2, "purchase": 3}
interactions['rating'] = interactions['action_type'].map(rating_map)

# Prepare data for collaborative filtering (Surprise library)
reader = Reader(rating_scale=(1, 3))
data = Dataset.load_from_df(interactions[['user_id', 'shoe_id', 'rating']], reader)
trainset, testset = train_test_split(data, test_size=0.2, random_state=42)

# Collaborative filtering model (SVD)
cf_model = SVD()
cf_model.fit(trainset)

# Content-based filtering using shoe attributes
shoes['features'] = shoes[['brand', 'type', 'material', 'color']].agg(' '.join, axis=1)
tfidf = TfidfVectorizer()
tfidf_matrix = tfidf.fit_transform(shoes['features'])
content_sim = cosine_similarity(tfidf_matrix)

# Hybrid recommendation function
def hybrid_recommend(user_id, top_n=3, alpha=0.6):
    all_shoes = shoes['shoe_id'].tolist()
    scores = []
    for shoe_id in all_shoes:
        # Collaborative filtering score
        cf_score = cf_model.predict(user_id, shoe_id).est

        # Content-based score (average similarity with purchased shoes)
        user_purchases = interactions[(interactions['user_id'] == user_id) & (interactions['action_type'] == 'purchase')]
        if not user_purchases.empty:
            purchased_ids = user_purchases['shoe_id'].values
            content_scores = []
            for pid in purchased_ids:
                idx1 = shoes[shoes['shoe_id'] == pid].index[0]
                idx2 = shoes[shoes['shoe_id'] == shoe_id].index[0]
                content_scores.append(content_sim[idx1][idx2])
            cb_score = np.mean(content_scores)
        else:
            cb_score = 0
        
        final_score = alpha * cf_score + (1 - alpha) * cb_score
        scores.append((shoe_id, final_score))

    # Sort and return top recommendations
    scores = sorted(scores, key=lambda x: x[1], reverse=True)
    recommended_ids = [shoe for shoe, score in scores[:top_n]]
    return shoes[shoes['shoe_id'].isin(recommended_ids)][['shoe_id', 'brand', 'model']]

# Demo: Recommend for user_id = 1 (Geeta)
print("Recommendations for Geeta (user_id = 1):")
print(hybrid_recommend(1))
