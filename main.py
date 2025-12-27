from modelscope import snapshot_download

snapshot_download("BAAI/bge-reranker-base",cache_dir="./models")

# from FlagEmbedding import FlagAutoModel

# FlagAutoModel.from_finetuned