# Synonymus

#### Video Demo: <https://youtu.be/lH_52IpO3j8>

### Description:
Synonymus is a project designed to help users enhance their vocabulary and learn new words!

### Project Structure:
- `project.py`
- `test_project.py`
- `report.csv`
- `requirements.txt`
- `README.md`

## __Usage__

```bash
python project.py

# Welcome to Synonymus!

This is a web-scraping program coded in Python. The user will be prompted to input a word they'd like to study. After that, the user will be asked to input a synonym for the word they entered.

- If the word does not exist, the user will be immediately notified with a specific message.
- If the word has multiple parts of speech (e.g., noun, verb, adjective), the user will need to specify which part of speech they want to work with.
- The process repeats until the user presses `Ctrl+D` to exit.

Once the user finishes, the program will:
1. Print the user's score.
2. Generate a CSV file (`report.csv`).
3. Display a report table with the following information:
    - The inputted words.
    - Their respective part of speech (in parentheses).
    - Synonyms of those words.
    - The user's answers.
    - Whether the answers were correct or not.

## Functionality

`project.py` contains five functions, including the main function.

### **main()**:
This function tracks:
- The number of questions asked.
- The number of correct answers given.

When the user presses `Ctrl+D`, it:
- Converts the score into a letter-based grade.
- Generates a `report.csv` file.
- Prints the report table as described above.

If a word does not exist in the thesaurus, a special message is displayed, and that word is excluded from the report and further processing. For compactness, only up to 5 synonyms are shown in the report table for each word.

### **get_soup()**:
This function prompts the user for a word and retrieves the HTML content from the word’s page on [Thesaurus.com](https://www.thesaurus.com).

### **get_types()**:
This function retrieves the available parts of speech for the inputted word and returns them as a list.

### **find_synonyms(w, current_type)**:
This function takes two arguments: the word (`w`) and the part of speech (`current_type`) the user wants. It returns the synonyms for that word, filtered by the selected part of speech.

### **percent_to_grade()**:
This function takes the user's score as a percentage and converts it into a letter-based grade.

### Author: Stepan Goyunyan
