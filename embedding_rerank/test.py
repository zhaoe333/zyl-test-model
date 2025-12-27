# 将res中的base64还原成wav
import requests

# 测试embedding接口
# response = requests.post(url="http://xxxxx/v1/embeddings",
#                          json={"input":["今天天气正好啊","下雨天气也不错呢"],
#                                "model":"local-model"})
# res = response.json()
# print(res)
# # 测试rerank接口
# response2 = requests.post(url="http://xxxx/v1/rerank",
#                          json={"documents":["今天天气正好啊","这道数学题真的很困难。","我喜欢吃苹果。"],
#                                "query":"今天天气怎么样？",
#                                "top_n":2,
#                                "return_documents":True,
#                                "model":"local-model"})
# res2 = response2.json()
# print(res2)

# 测试rerank接口
response2 = requests.post(url="http://xxxxx/api/rerank",
                         json={"documents":["今天天气正好啊","这道数学题真的很困难。","我喜欢吃苹果。"],
                               "query":"今天天气怎么样？",
                               "top_n":2,
                               "return_documents":True,
                               "model":"local-model"})
res2 = response2.json()
print(res2)