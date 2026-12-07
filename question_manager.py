class QuestionManager:
    defaultTopicMarks = 100
    def __init__(self, questions=None, maxTopicMarks = defaultTopicMarks):
        if questions is None:
            self.questions = []
        else:
            self.questions = list(questions)
        self.max_marks_per_topic = maxTopicMarks

    def get_questions(self):
        return self.questions

    def __str__(self):
        return f"QuestionManager(total_questions={len(self.questions)})"
    def __repr__(self):
        return f"QuestionManager(questions={self.questions!r}, " f"max_marks_per_topic={self.max_marks_per_topic!r})"

    def add_question(self, question):
        pass
    def remove_question(self, question):
        pass
    def edit_question(self, old_question, new_question):
        pass
    def search_by_text(self, text):
        pass
    def search_by_total_marks(self, total_marks):
        pass
    def get_questions_by_topic_and_last_attempt(self, topic, last_attempt):
        pass
    def get_category_count_per_topic(self):
        pass
    def get_total_marks_per_topic(self, topics):
        pass
    def get_last_attempt_count_per_topic(self):
        pass
    def load_from_file(self, file_name):
        pass
    def save_to_file(self, file_name):
        pass