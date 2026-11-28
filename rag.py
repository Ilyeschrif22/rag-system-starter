from app.ingestion import add_document, add_pdf
from app.retrieval import search_documents


while True:
    print("\n1. Add what you learned")
    print("2. Add PDF document")
    print("3. Search your knowledge")
    print("4. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        text = input("\nWhat did you learn? ")

        if text.strip():
            document_id = add_document(text)
            print("Document saved:", document_id)

    elif choice == "2":
        file_path = input("\nEnter PDF path (for example, documents/chapitre1.1.pdf): ").strip()

        if not file_path:
            print("Please enter the path to a PDF.")
            continue

        try:
            chunks_count = add_pdf(file_path)

            if chunks_count:
                print(f"PDF added successfully: {chunks_count} chunks")
            else:
                print("No text found in PDF.")

        except Exception as e:
            print("Error processing PDF:", e)

    elif choice == "3":
        question = input("\nWhat do you want to search for? ")

        if question.strip():
            results = search_documents(question)

            print("\nRelated documents:")

            for index, result in enumerate(results):
                if index > 0:
                    print("***")
                print("Document:", result["source"])
                print("Result:", result["document"])

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option.")
