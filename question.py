class Question:
    def __init__(self, text, options, answers, marks_per_answer, topic, last_attempt):
        # Data validation to ensure that all question data fits within established parameters.
        if not isinstance(text, str) or not text.strip():
            raise ValueError("ERROR: Text cannot be empty.")
        if not isinstance(options, dict) or set(options) != {"a", "b", "c", "d"}:
            raise ValueError("ERROR: Options must fall under keys a, b, c or d.")
        if not isinstance(answers, set) or not answers or not answers <= set(options):
            raise ValueError("ERROR: Answers cannot leave any option key empty.")
        if marks_per_answer < 1 or marks_per_answer > 5:
            raise ValueError("ERROR: Marks per answer must be between 1 and 5.")
        if not isinstance(topic, str) or not topic.strip():
            raise ValueError("ERROR: Topic cannot be empty.")
        if not isinstance(last_attempt, bool):
            raise ValueError("ERROR: Last attempt must be a boolean.")

        # Initialises question.
        self.text = text
        self.options = options
        self.answers = answers
        self.marks_per_answer = marks_per_answer
        self.topic = topic
        self.last_attempt = last_attempt

    # Getters, acquire the part of a question, the part which is acquired by each method is stated in its name.
    def get_text(self):
        return self.text
    def get_options(self):
        return self.options
    def get_answers(self):
        return self.answers
    def get_marks_per_answer(self):
        return self.marks_per_answer
    def get_topic(self):
        return self.topic
    def get_last_attempt(self):
        return self.last_attempt

    # Returns string values that represent entire questions.
    def __str__(self):
        return f"Question(text={self.text}, options={self.options}, answers={self.answers}, marks_per_answer={self.marks_per_answer}, topic={self.topic}, last_attempt={self.last_attempt})"
    def __repr__(self):
        return f"Question(text={self.text}, options={self.options}, answers={self.answers}, marks_per_answer={self.marks_per_answer}, topic={self.topic}, last_attempt={self.last_attempt})"

    def __eq__(self, other):
        if isinstance(other, Question):
            return self.text == other.text
        return None

    # Returns hash value.
    def __hash__(self):
        return hash(self.text)

    # Acquires the total marks on a question.
    def get_total_marks(self):
        return self.marks_per_answer * len(self.answers)