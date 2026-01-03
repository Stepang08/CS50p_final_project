import requests
import inflect
import csv
import ast
from tabulate import tabulate
from bs4 import BeautifulSoup


def main():
    p = inflect.engine()
    score = 0
    questions_count = 0
    with open("report.csv", mode="w", newline="") as file:
        pass
    with open("report.csv", "a") as csvfile:
        writer = csv.DictWriter(
            csvfile, fieldnames=["word", "synonyms", "your answer", "status"]
        )
        writer.writeheader()
    try:
        while True:
            word = input("Input word: ")
            types = get_types(word)
            if types:
                types = list(set(types))

                if len(types) > 1:
                    question = p.join(types, conj="or")
                    current_type = input(question + "? ")
                else:
                    current_type = types[0]
                synonyms = find_synonyms(word, current_type)
                answer = input("Input synonym: ")
                if answer in synonyms:
                    score += 1
                questions_count += 1
                mydict = {
                    "word": f"{word} ({current_type})",
                    "synonyms": synonyms,
                    "your answer": answer,
                    "status": "",
                }
                if answer in synonyms:
                    mydict["status"] = "correct"
                else:
                    mydict["status"] = "incorrect"

                with open("report.csv", "a") as csvfile:
                    writer = csv.DictWriter(
                        csvfile,
                        fieldnames=["word", "synonyms", "your answer", "status"],
                    )
                    writer.writerow(mydict)
            else:
                print("No such word in directory")

    except EOFError:
        print()
        percent = round(100 * score / questions_count)
        print(f"Your grade is {percent_to_grade(percent)}")

        with open("report.csv") as file:
            reader = csv.reader(file)
            data = list(reader)
            for i in range(1, len(data)):
                if len(data[i][1]) > 5:
                    data[i][1] = ", ".join(ast.literal_eval(data[i][1])[:5])
            print(tabulate(data[1:], headers=data[0], tablefmt="fancy_grid"))


def get_soup(w):
    url = f"https://www.thesaurus.com/browse/{w}"
    response = requests.get(url)
    return BeautifulSoup(response.text, "html.parser")


def get_types(w):
    soup = get_soup(w)
    section = soup.find(attrs={"data-type": "synonym-antonym-module"})
    if section:
        strong_tags = section.find_all("strong")
        ids = []
        for strong_tag in strong_tags:
            ids.append(
                strong_tag.text.replace(" ", "-").replace(",", "").replace(";", "")
            )
        types = []
        for id in ids:
            span_tags = section.find("p", id=id)
            types.append(span_tags.text.split()[0])
        return types


def find_synonyms(w, current_type):
    soup = get_soup(w)
    types = get_types(w)
    synonyms = []
    i = 0
    cards = soup.find_all(attrs={"data-type": "synonym-and-antonym-card"})

    for card in cards:
        if types[i] == current_type:
            word_links = card.find_all("div")[4].find_all("a")
            for word_link in word_links:
                synonyms.append(word_link.text)
        i += 1
    return synonyms


def percent_to_grade(percent):
    if percent >= 90:
        return "A"
    elif percent >= 80:
        return "B"
    elif percent >= 70:
        return "C"
    elif percent >= 60:
        return "D"
    else:
        return "F"


if __name__ == "__main__":
    main()
