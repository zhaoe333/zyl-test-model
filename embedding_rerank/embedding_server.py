from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os
from FlagEmbedding import FlagAutoModel,FlagAutoReranker
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

enable_reranker = os.getenv("ENABLE_RERANKER", "true").lower() == "true"


app = FastAPI()

model_dir = "/opt"
embedding_model_path = os.path.join(model_dir, "bge-small-zh-v1.5")
rerank_model_path = os.path.join(model_dir, "bge-reranker-base")

# 1. 初始化模型 (启动时加载)
# Embedding 模型 (使用达摩院模型)
embedding_model = FlagAutoModel.from_finetuned(embedding_model_path,
                                     query_instruction_for_retrieval="为这个句子生成表示以用于检索相关文章：",
                                     use_fp16=True)

reranker_model = None
# Rerank 模型 (使用 Hugging Face 模型)
if enable_reranker:
    reranker_model = FlagAutoReranker.from_finetuned(rerank_model_path,
                                            query_max_length=256,
                                            passage_max_length=512,
                                            use_fp16=True) 
# 2. 定义请求/响应模型
class EmbeddingRequest(BaseModel):
    input: str|List[str]
    model: str = "local-model"

class EmbeddingResponse(BaseModel):
    object: str = "list"
    data: list
    model: str
    usage: Optional[dict] = None

class EmbeddingItem(BaseModel):
    object: str = "embedding"
    embedding: List[float]
    index: int

class RerankRequest(BaseModel):
    query: str
    documents: List[str]
    top_n: Optional[int] = None
    model: str = "local-model"
    return_documents: bool = True

class RerankResult(BaseModel):
    index: int
    relevance_score: float
    document: Optional[str] = None

class RerankResponse(BaseModel):
    results: List[RerankResult]


class OllamaRerankResult(BaseModel):
    index: int
    relevance_score: float

class OllamaRerankResponse(BaseModel):
    results: List[OllamaRerankResult]

# 3. API 路由
@app.post("/v1/embeddings", response_model=EmbeddingResponse)
async def create_embeddings(request: EmbeddingRequest):
    """OpenAI 风格的 embedding 接口"""
    # 单文本处理
    if isinstance(request.input, str):
        inputs = [request.input]
    # 多文本处理
    elif isinstance(request.input, list):
        inputs = request.input
    
    embeddings = embedding_model.encode(inputs)

    response_data = [
        EmbeddingItem(embedding=embedding.tolist(), index=i)
        for i, embedding in enumerate(embeddings)
    ]
    
    return EmbeddingResponse(
        data=response_data,
        model=request.model,
        usage={"total_tokens": len(inputs)}
    )

@app.post("/v1/rerank", response_model=RerankResponse)
async def rerank_documents(request: RerankRequest):
    if not enable_reranker or reranker_model is None:
        raise HTTPException(status_code=503, detail="Reranker model is not enabled.")
    """重排序接口"""
    scores = []
    pairs = [[request.query, doc] for doc in request.documents]
    scores = reranker_model.compute_score(pairs, normalize=True)
    # 创建带索引的结果
    indexed_results = list(enumerate(scores))
    # 按分数排序
    indexed_results.sort(key=lambda x: x[1], reverse=True)
    # 应用 top_n 过滤
    if request.top_n is not None:
        indexed_results = indexed_results[:request.top_n]
    
    # 构建响应
    results = [
        RerankResult(index=index, relevance_score=score)
        for index, score in indexed_results
    ]
    logger.info(f"Rerank results: {results}")
    return RerankResponse(results=results)


@app.post("/api/rerank", response_model=OllamaRerankResponse)
async def rerank_documents(request: RerankRequest):
    """
    ollama适配的rerank接口
    """
    if not enable_reranker or reranker_model is None:
        raise HTTPException(status_code=503, detail="Reranker model is not enabled.")
    """重排序接口"""
    scores = []
    pairs = [[request.query, doc] for doc in request.documents]
    scores = reranker_model.compute_score(pairs, normalize=True)
    # 创建带索引的结果
    indexed_results = list(enumerate(scores))
    # 按分数排序
    indexed_results.sort(key=lambda x: x[1], reverse=True)
    # 应用 top_n 过滤
    if request.top_n is not None:
        indexed_results = indexed_results[:request.top_n]
    
    # 构建响应
    results = [
        OllamaRerankResult(index=index, relevance_score=score)
        for index, score in indexed_results
    ]
    logger.info(f"Rerank results: {results}")
    return OllamaRerankResponse(results=results)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)