# Evaluation plan

## Automated functional checks
The pytest suite covers skill extraction, skill-gap calculation, similarity score bounds, empty-input handling, recommendation generation and unsupported file types. GitHub Actions runs these checks on pushes and pull requests.

## Model evaluation (future work)
This prototype uses a pretrained sentence embedding model; it does not fine-tune/train a model. To measure job-matching quality, assemble a consented and anonymized labelled dataset of resume/job pairs with human relevance judgments. Split by candidate (not random text chunks) into train/validation/test sets to avoid leakage. Report Precision@5, Recall@5, nDCG@5, and calibration/error analysis. Compare the embedding model against the TF-IDF baseline. Do not present the similarity percentage as a hiring probability.

## Known risks
Keyword extraction can miss synonyms, abbreviations and context. Embeddings may encode irrelevant similarities. Resume data is sensitive; minimize retention and do not log uploaded document contents.
