from datetime import datetime


def get_current_datetime():
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")


def calculator(expression):
    return eval(expression)


def word_counter(text):
    return len(text.split())


while True:
    query = input("You: ").lower()

    if "time" in query:
        print(get_current_datetime())

    elif "calculate" in query:
        expr = query.replace("calculate", "")
        print(calculator(expr))

    elif "count words" in query:
        text = query.replace("count words", "")
        print(word_counter(text))

    elif query == "exit":
        break
