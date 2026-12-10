import csv

import question


class QuestionManager:
    def __init__(self, questions=None):
        if questions is None:
            self.questions = []
        else:
            self.questions = list(questions)

    def get_questions(self):
        return self.questions

    def __str__(self):
        return f"QuestionManager(totalQuestions={len(self.questions)})"
    def __repr__(self):
        return f"QuestionManager(questions={self.questions!r}"

    def add_question(self, question):
        qTopic = question.get_topic()
        if self.get_total_marks_per_topic(qTopic) > 20:
            print(f"ERROR: Cannot add question with topic {qTopic} as this would exceed 20 marks.")
        else:
            self.questions.append(question)
    def remove_question(self, question):
        if question in self.questions:
            self.questions.remove(question)
        else:
            print("ERROR: Question not found.")
    def edit_question(self, old_question, new_question):
        if old_question in self.questions:
            index = self.questions.index(old_question)
            if self.get_total_marks_per_topic(old_question) > 20:
                print(f"ERROR: Cannot edit question with topic {old_question} as this would exceed 20 marks.")
            else:
                self.questions[index] = new_question
        else:
            print("ERROR: Question not found.")

    def search_by_text(self, text):
        matchList = []
        for question in self.questions:
            if question.get_text() == text:
                matchList.append(question)
        return matchList
    def search_by_total_marks(self, total_marks):
        matchList = []
        for question in self.questions:
            if question.get_total_marks() == total_marks:
                matchList.append(question)
        return matchList

    def get_questions_by_topic_and_last_attempt(self, topic, last_attempt):
        matchList = []
        for question in self.questions:
            if topic == question.get_topic() and question.get_last_attempt() == last_attempt:
                matchList.append(question)
        return matchList
    def get_category_count_per_topic(self):
        counts = {}
        for question in self.questions:
            topic = question.topic
            counts[topic] = counts.get(topic, 0) + 1
        return counts
    def get_total_marks_per_topic(self, topics):
        markTotals = {}
        for topic in topics:
            markTotals[topic] = 0
        for question in self.questions:
            markTotals[question.get_topic()] += question.get_total_marks()
        return markTotals
    def get_last_attempt_count_per_topic(self):
        attemptCounts = {}
        for question in self.questions:
            topic = question.get_topic()
            attempt = question.get_last_attempt()
            if topic not in attemptCounts:
                attemptCounts[topic] = {}
            attemptCounts[topic][attempt] = attemptCounts[topic].get(attempt, 0) + 1
        return attemptCounts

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

    def save_to_file(self, file_name):
        with open(file_name, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["text", "option_a", "option_b", "option_c", "option_d", "answers", "marks_per_answer", "topic", "last_attempt"])
            for question in self.questions:
                options = question.get_options()
                answers = ",".join(sorted(question.get_answers()))
                writer.writerow([question.get_text(), options["a"], options["b"], options["c"], options["d"], answers, question.Question.get_marks_per_answer(), question.Question.get_topic(), question.get_last_attempt()])