import json

from step1 import hotels_data, hotel_details_text
from step2 import chain


def answer_hotel_question(question: str) -> str:
    """Simple agent that answers questions using hotel files as context."""
    
    # Prepare context from loaded files
    hotel_context = f"""
{hotel_details_text}

Hotels JSON Summary:
{json.dumps(hotels_data, indent=2, ensure_ascii=False)}
"""
    
    # Invoke the chain
    response = chain.invoke({
        "hotel_context": hotel_context,
        "question": question
    })
    
    return response.content


if __name__ == "__main__":
    sample_question = input("Enter your hotel question: ")
    answer = answer_hotel_question(sample_question)
    print("Question:", sample_question)
    print("Answer:", answer)
    