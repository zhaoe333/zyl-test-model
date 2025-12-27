# 使用 Python 3.10.15 轻量镜像（Debian 12）
FROM xxxx/public/python:3.10.15-slim

# 设置时区（可选）
ENV TZ=Asia/Shanghai
RUN ln -snf /usr/share/zoneinfo/$TZ /etc/localtime && echo $TZ > /etc/timezone

# 安装ffmpeg和debian开发库（gcc等）
RUN sed -i 's@deb.debian.org@mirrors.aliyun.com@g' /etc/apt/sources.list.d/debian.sources \
    && sed -i 's@security.debian.org@mirrors.aliyun.com@g' /etc/apt/sources.list.d/debian.sources \
    && apt update \
    && apt install -y --no-install-recommends \
        ffmpeg \
        build-essential \
    &&rm -rf /var/lib/apt/lists/*

# 安装 paddlepaddle, PaddleSpeech.主要aistudio-sdk一定要制定0.2版本，默认的版本会出bug。
RUN pip install --no-cache-dir paddlepaddle==2.6.2 -i https://www.paddlepaddle.org.cn/packages/stable/cpu/ && \
    pip install --no-cache-dir paddlespeech==1.5.0 aistudio-sdk==0.2.6 -i https://pypi.tuna.tsinghua.edu.cn/simple

# 复制nltk数据到容器中
COPY nltk_data /root/nltk_data

COPY test.wav test.wav

# 执行测试tts指令 提前下载模型
RUN paddlespeech asr -y --model conformer_wenetspeech --decode_method attention_rescoring --sample_rate 16000 --input test.wav

# 复制application.yaml到容器中
COPY application.yaml application.yaml

# 暴露端口
EXPOSE 8090

# 启动服务
CMD ["bash","-c","paddlespeech_server start --config_file application.yaml"]