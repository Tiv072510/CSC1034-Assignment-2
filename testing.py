import question
import question_manager
# Question constructor valid
question.Question("What is 9 + 10?", {"a": "18", "b": "19", "c": "20", "d": "21"}, {"b"}, 3, "Maths", False)
# Question constructor borderline
question.Question("?", {"a": ":)"}, {"a"}, 5, "A", True)
# Question constructor erroneous
question.Question("", {"a", "b", "c", "d", "e"}, {"nah you dont get an answer"}, 65336, 4, "Probably got it right idk")