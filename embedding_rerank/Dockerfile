FROM xxxx/public/git:latest as base

WORKDIR /opt

# 安装lfs
RUN git lfs install
# 下载模型 删除不必要的文件以节省空间
RUN git clone https://www.modelscope.cn/BAAI/bge-small-zh-v1.5.git && \
    git clone https://www.modelscope.cn/BAAI/bge-reranker-base.git

RUN rm -rf bge-reranker-base/pytorch_model.bin && \
    rm -rf bge-reranker-base/onnx

FROM rxxxx/public/python:3.10.15-slim as runtime

WORKDIR /opt

# 复制模型文件到运行时镜像中
COPY --from=base /opt/bge-small-zh-v1.5 /opt/bge-small-zh-v1.5
COPY --from=base /opt/bge-reranker-base /opt/bge-reranker-base

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

COPY . .

EXPOSE 8000

CMD ["python","embedding_server.py"]
