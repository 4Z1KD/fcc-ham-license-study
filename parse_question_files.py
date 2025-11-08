import json

# Path to the input text file
txt_file_path = "extra.txt"  # Update with your file's path

# Read the text file with utf-8 encoding
with open(txt_file_path, "r", encoding="utf-8") as file:
    content = file.read()

# Split the content into questions based on the separator "~~"
raw_questions = content.split("~~")
questions = []

# Process each question block
for raw_question in raw_questions:
    lines = [line.strip() for line in raw_question.splitlines() if line.strip()]
    
    if len(lines) < 3:
        continue  # Skip any incomplete entries

    question_text = lines[1]  # The second line is the question
    options = lines[2:6]  # The next four lines are the answer choices
    
    # Extract correct answer
    try:
        correct_answer = lines[0].split("(")[1].split(")")[0].strip()  # Extract the letter inside parentheses
        if len(correct_answer) == 1 and correct_answer.isalpha():
            correct_index = ord(correct_answer.upper()) - ord('A')  # Convert 'A' to 0, 'B' to 1, etc.
        else:
            raise ValueError(f"Unexpected correct answer format: {correct_answer}")
    except (IndexError, ValueError) as e:
        print(f"Error processing question: {lines[0]}. Error: {e}")
        continue  # Skip this question if there's an issue

    questions.append({
        "question": question_text,
        "options": options,
        "correct": correct_index
    })

# Path to the output JSON file
json_output_path = "extra.json"  # Update with your desired output path

# Save the extracted questions to a JSON file
with open(json_output_path, "w", encoding="utf-8") as json_file:
    json.dump(questions, json_file, indent=4)

print(f"Questions have been successfully extracted to {json_output_path}")
