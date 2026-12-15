# Read text file
with open("documents/text/sample.txt", "r", encoding="utf-8") as file:
    content = file.read()

# Display complete content
print("--- TEXT FILE CONTENT ---")
print(content)

# Read individual lines
print("--- INDIVIDUAL LINES ---")

with open("documents/text/sample.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
