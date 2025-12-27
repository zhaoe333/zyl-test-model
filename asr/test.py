# 将res中的base64还原成wav
import base64
import soundfile
import io
import requests
from io import BytesIO

def wav_to_base64(wav_path):
    # 读取 WAV 文件（返回音频数据和采样率）
    data, samplerate = soundfile.read(wav_path)
    
    # 将音频数据写入内存中的 WAV 文件（BytesIO）
    buffer = BytesIO()
    soundfile.write(buffer, data, samplerate, format='WAV')
    
    # 获取字节数据并编码为 Base64
    wav_bytes = buffer.getvalue()
    base64_str = base64.b64encode(wav_bytes).decode('utf-8')
    
    return base64_str

audio_data = wav_to_base64("test.wav")

response = requests.post(url="http://10.10.11.7:8090/paddlespeech/asr",json={"audio":audio_data,"audio_format":"wav","sample_rate":8000,"lang":"zh","punc":1})

# 获取respones的内容 json格式
res = response.json()

print(res)