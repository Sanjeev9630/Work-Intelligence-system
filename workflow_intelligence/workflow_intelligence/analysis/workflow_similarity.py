from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class WorkflowSimilarity:

    def find_similar(self, target, workflows):
        corpus = [" ".join(w.steps) for w in workflows]
        vec = CountVectorizer()
        X = vec.fit_transform(corpus)
        scores = cosine_similarity(X[0], X)[0]
        return scores
