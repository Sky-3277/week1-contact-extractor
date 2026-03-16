import re
import json

# Step 1: read text file
with open("input/sample.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Step 2: define regex patterns
email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+"
phone_pattern = r"(?:\+1[-.\s]?)?(?:\(?\d{3}\)?[-.\s]?)\d{3}[-.\s]?\d{4}"

# Step 3: find matches
emails = re.findall(email_pattern, text)
phone_numbers = re.findall(phone_pattern, text)

# Step 4: build result
result = {
    "emails": emails,
    "phone_numbers": phone_numbers
}

# Step 5: print JSON nicely
print(json.dumps(result, indent=2))

# Step 6: save to output.json
with open("output/output.json", "w", encoding="utf-8") as output_file:
    json.dump(result, output_file, indent=2)