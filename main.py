from transformers import pipeline

summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summarize_email(email_text):
    summary = summarizer(email_text, max_length=50, min_length=5, do_sample=False)
    return summary[0]['summary_text']

if __name__ == "__main__":
    email_text = input("Paste your email to summarize: ")
    print("\nSummary:\n", summarize_email(email_text))



