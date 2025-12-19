from step3 import answer_hotel_question


# Test queries
queries = [
    "List all hotels and their cities",
    "What is the address of the first hotel?",
    "What meal plans are available?",
    "Tell me about room types in these hotels"
]

for query in queries:
    answer = answer_hotel_question(query)
    print(f"Q: {query}")
    print(f"A: {answer}\n")
    