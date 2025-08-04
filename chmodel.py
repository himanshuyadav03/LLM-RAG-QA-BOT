from fastembed import TextEmbedding

models = TextEmbedding.list_supported_models()
print("Supported FastEmbed models:")
for model in models:
    print("-", model)
