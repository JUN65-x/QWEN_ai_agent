from langchain_community.embeddings import DashScopeEmbeddings

model =DashScopeEmbeddings()

#不用invoke stream

print(model.embed_query("我是中国人"))
print(model.embed_documents(["我是中国人","我是美国人","我喜欢吃苹果"]))