book = {}
book["title"] = "Alkimyogar"
book["author"] = "Paulo Coelho"
book["price"] = 50000
book["pages"] = 200
print(book)
print("\n")
print("=============== Yangi dictionary ===============")
print(book["title"])
book["price"] = 60000
book["pages"] = 250
del book["author"]
print(book)