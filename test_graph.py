from app.graph.workflow import workflow


while True:

    question = input(
        "\nQuestion: "
    )

    if question.lower() == "exit":
        break

    result = workflow.invoke(
        {
            "question":
            question
        }
    )

    print("\nRoute:")
    print(result["route"])

    print("\nAnswer:")
    print(result["answer"])