from transformers import pipeline

summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summarize_email(email_text):
    summary = summarizer(email_text, max_length=50, min_length=5, do_sample=False)
    return summary[0]['summary_text']

if __name__ == "__main__":
    print("=== Email Summarizer ===")
    print("Type or paste your email, then press Enter.")
    print("Type 'q' or 'quit' to exit.")

    while True:
        email_text = input("\nPaste your email to summarize:\n")
        if email_text.lower() in ['q', 'quit', 'exit']:
            print("Exiting. Have a great day!")
            break
        print("\nSummary:\n", summarize_email(email_text))
