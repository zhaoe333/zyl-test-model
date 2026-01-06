from modelscope import snapshot_download

snapshot_download("iic/punc_ct-transformer_zh-cn-common-vocab272727-pytorch",cache_dir="./models")

# from FlagEmbedding import FlagAutoModel

# FlagAutoModel.from_finetuned