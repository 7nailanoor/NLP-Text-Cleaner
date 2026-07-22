from cleaner.cleaning import clean_text
from cleaner.tokenizer import tokenize_text
from cleaner.stemmer import stem_words
from cleaner.lemmatizer import lemmatize_words

from extractor.email import extract_emails
from extractor.phone import extract_phones
from extractor.url import extract_urls

from analyzer.stats import get_text_stats
from analyzer.frequency import word_frequency

from visualization.charts import plot_frequency
from utils.report_generator import generate_report
from utils.pdf_reader import read_pdf

# print("=" * 50)
# print("TEXTCLEAN PRO")
# print("=" * 50)

# text = input("\nEnter Text:\n\n")

from utils.file_handler import read_text_file

print("\n===== TEXTCLEAN PRO =====")
print("1. Enter Text")
print("2. Load TXT File")
print("3. Load PDF File")
print("4. Exit")

choice = input("\nChoose option: ")

if choice == "1":
    text = input("\nEnter Text:\n")

elif choice == "2":
    filepath = input("\nEnter file path: ")

    text = read_text_file(filepath)

# elif choice == "3":
#     exit()
elif choice == "3":
    #     pdf_path = input("\nEnter PDF file path: ")

    #     text = read_pdf(pdf_path)
    pdf_path = input("\nEnter PDF file path: ").strip().strip('"')
    text = read_pdf(pdf_path)
elif choice == "4":
    exit()

else:
    print("Invalid Choice")
    exit()


cleaned_text = clean_text(text)
with open("reports/cleaned_text.txt", "w", encoding="utf-8") as file:
    file.write(cleaned_text)

tokens = tokenize_text(cleaned_text)

stems = stem_words(tokens)

lemmas = lemmatize_words(tokens)

emails = extract_emails(text)

phones = extract_phones(text)

urls = extract_urls(text)

stats = get_text_stats(text)

freq_df = word_frequency(tokens)

freq_df.to_csv("reports/word_frequency.csv", index=False)

print("\nCSV file saved!")

print("\nCLEANED TEXT")
print(cleaned_text)

print("\nTOKENS")
print(tokens)

print("\nSTEMMING")
print(stems)

print("\nLEMMATIZATION")
print(lemmas)

print("\nEMAILS")
print(emails)

print("\nPHONES")
print(phones)

print("\nURLS")
print(urls)

print("\nSTATISTICS")

for key, value in stats.items():
    print(f"{key}: {value}")

print("\nTOP WORDS")

print(freq_df.head(10))

plot_frequency(freq_df)


generate_report(stats, emails, phones, urls)
