import matplotlib.pyplot as plt
import os


def plot_frequency(df):

    os.makedirs("reports", exist_ok=True)

    top = df.head(10)

    plt.figure(figsize=(8, 5))

    plt.bar(top["Word"], top["Frequency"])

    plt.title("Top 10 Words")

    plt.xlabel("Words")

    plt.ylabel("Frequency")

    plt.tight_layout()

    plt.savefig("reports/top_words.png")

    plt.show()
