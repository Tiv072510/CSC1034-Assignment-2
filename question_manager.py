# Imports necessary classes and libraries.
import csv
import question

# Initialises question manager.
class QuestionManager:
    def __init__(self, questions=None):
        if questions is None:
            self.questions = []
        else:
            self.questions = list(questions)

    # Acquires the questions.
    def get_questions(self):
        return self.questions

    # Returns strings from question manager itself
    def __str__(self):
        return f"QuestionManager(totalQuestions={len(self.questions)})"
    def __repr__(self):
        return f"QuestionManager(questions={self.questions!r}"

    # Add a question to question manager.
    def add_question(self, Question):
        qTopic = Question.get_topic()
        if self.get_total_marks_per_topic(qTopic) > 20:
            print(f"ERROR: Cannot add question with topic {qTopic} as this would exceed 20 marks.")
        else:
            self.questions.append(Question)
    # Removes a question from question manager.
    def remove_question(self, Question):
        if Question in self.questions:
            self.questions.remove(Question)
        else:
            print("ERROR: Question not found.")
    # Edits a question within question manager.
    def edit_question(self, old_question, new_question):
        if old_question in self.questions:
            index = self.questions.index(old_question)
            if self.get_total_marks_per_topic(old_question) > 20:
                print(f"ERROR: Cannot edit question with topic {old_question} as this would exceed 20 marks.")
            else:
                self.questions[index] = new_question
        else:
            print("ERROR: Question not found.")

    # Produces and outputs a list of all questions that match the string given by the user.
    def search_by_text(self, text):
        matchList = []
        for Question in self.questions:
            if Question.get_text() == text:
                matchList.append(Question)
        return matchList
    # Produces and outputs a list of all questions that have a total mark value matching the value given by the user.
    def search_by_total_marks(self, total_marks):
        matchList = []
        for Question in self.questions:
            if Question.get_total_marks() == total_marks:
                matchList.append(Question)
        return matchList

    # Creates and returns a list containing every question that matches the string and boolean value given by the user.
    def get_questions_by_topic_and_last_attempt(self, topic, last_attempt):
        matchList = []
        for Question in self.questions:
            if topic == Question.get_topic() and Question.get_last_attempt() == last_attempt:
                matchList.append(Question)
        return matchList
    # Creates and returns a dictionary which maps topic to the total number of questions.
    def get_category_count_per_topic(self):
        counts = {}
        for Question in self.questions:
            topic = Question.topic
            counts[topic] = counts.get(topic, 0) + 1
        return counts
    # Creates and returns a dictionary which maps each topic to the total number of marks found in all of the questions in that topic.
    def get_total_marks_per_topic(self, topics):
        markTotals = {}
        for topic in topics:
            markTotals[topic] = 0
        for Question in self.questions:
            markTotals[Question.get_topic()] += Question.get_total_marks()
        return markTotals
    # Creates and returns a dictionary which maps last_attempt to the total number of questions of that topic with the last attempt value found in the system.
    def get_last_attempt_count_per_topic(self):
        attemptCounts = {}
        for Question in self.questions:
            topic = Question.get_topic()
            attempt = Question.get_last_attempt()
            if topic not in attemptCounts:
                attemptCounts[topic] = {}
            attemptCounts[topic][attempt] = attemptCounts[topic].get(attempt, 0) + 1
        return attemptCounts

    # Loads questions from the given CSV file.
    def load_from_file(self, file_name):
        with open(file_name, newline="") as file:
            for row in csv.DictReader(file):
                try:
                    if None in row or None in row.values():
                        raise ValueError("ERROR: Invalid csv file.")
                    options = {"a": row["option_a"], "b": row["option_b"], "c": row["option_c"], "d": row["option_d"]}
                    answers = set()
                    for answer in row["answers"].split(","):
                        answers.add(answer.strip())
                    last_text = row["last_attempt"].strip().lower()
                    if last_text != "true" and last_text != "false":
                        raise ValueError("ERROR: Last attempt must be true or false.")
                    self.add_question(question.Question(row["text"], options, answers, int(row["marks_per_answer"]), row["topic"], last_text == "true"))
                except (KeyError, ValueError) as error:
                    raise ValueError("ERROR: Invalid row: " + str(error))

    # Adds question to the given CSV file.
    def save_to_file(self, file_name):
        with open(file_name, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["text", "option_a", "option_b", "option_c", "option_d", "answers", "marks_per_answer", "topic", "last_attempt"])
            for Question in self.questions:
                options = Question.get_options()
                answers = ",".join(sorted(Question.get_answers()))
                writer.writerow([Question.get_text(), options["a"], options["b"], options["c"], options["d"], answers, Question.Question.get_marks_per_answer(), Question.Question.get_topic(), Question.get_last_attempt()])