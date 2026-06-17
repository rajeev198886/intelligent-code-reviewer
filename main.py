from reviewer import review_code

filename = input("Enter code file name: ")

with open(filename, "r", encoding="utf-8") as file:
    code = file.read()

result = review_code(code)

print("\n" + "="*60)
print("AI CODE REVIEW")
print("="*60)
print(result)

with open("report.md", "w", encoding="utf-8") as report:
    report.write(result)

print("\n✅ Report saved as report.md")