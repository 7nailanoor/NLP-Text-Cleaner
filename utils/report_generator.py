# def generate_report(
#     stats,
#     emails,
#     phones,
#     urls
# ):

#     report = f"""
# ========== TEXTCLEAN PRO REPORT ==========

# Word Count: {stats["Word Count"]}

# Character Count: {stats["Character Count"]}

# Sentence Count: {stats["Sentence Count"]}

# Vocabulary Size: {stats["Vocabulary Size"]}

# Emails Found: {len(emails)}

# Phone Numbers Found: {len(phones)}

# URLs Found: {len(urls)}

# =========================================
# """

#     with open(
#         "reports/summary_report.txt",
#         "w",
#         encoding="utf-8"
#     ) as file:

#         file.write(report)

#     print("\nReport saved successfully!")


def generate_report(stats, emails, phones, urls):

    report = f"""
========== TEXTCLEAN PRO REPORT ==========

Word Count: {stats["Word Count"]}

Character Count: {stats["Character Count"]}

Sentence Count: {stats["Sentence Count"]}

Vocabulary Size: {stats["Vocabulary Size"]}

Emails Found: {len(emails)}

Phone Numbers Found: {len(phones)}

URLs Found: {len(urls)}

=========================================
"""

    with open("reports/summary_report.txt", "w", encoding="utf-8") as file:
        file.write(report)

    print("Report saved successfully!")
