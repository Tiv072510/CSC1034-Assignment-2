import question
import question_manager
# IMPORTANT: Comment out lines commented as "erroneous" after testing them.
# Question constructor valid
question.Question("What is 9 + 10?", {"a": "18", "b": "19", "c": "20", "d": "21"}, {"b"}, 3, "Maths", False)
print("Data accepted")
# Question constructor borderline
question.Question("?", {"a": ":)", "b": "nah", "c": "maybe", "d": "yes"}, {"a"}, 5, "A", True)
print("Data accepted")
# Question constructor erroneous
question.Question("", {"a": "18", "b": "19", "c": "20", "d": "21"}, {"b"}, 3, "Maths", False)
question.Question("What is 9 + 10?", {"a"}, {"b"}, 3, "Maths", False)
question.Question("What is 9 + 10?", {"a": "18", "b": "19", "c": "20", "d": "21"}, {"no answer here :0"}, 3, "Maths", False)
question.Question("What is 9 + 10?", {"a": "18", "b": "19", "c": "20", "d": "21"}, {"b"}, 65536, "Maths", False)
question.Question("What is 9 + 10?", {"a": "18", "b": "19", "c": "20", "d": "21"}, {"b"}, 3, "", False)
question.Question("What is 9 + 10?", {"a": "18", "b": "19", "c": "20", "d": "21"}, {"b"}, 3, "Maths", 4)