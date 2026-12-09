from question import Question
import csv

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
        pass
    def get_last_attempt_count_per_topic(self):
        pass

    def load_from_file(self, file_name):
        pass

    def save_to_file(self, file_name):
        pass