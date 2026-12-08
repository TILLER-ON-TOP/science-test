import unittest
from unittest.mock import patch
from app import check_answer, run_quiz

class TestQAMechanic(unittest.TestCase):
    def test_exact_match(self):
        self.assertTrue(check_answer("git init", "git init"))

    def test_case_and_whitespace_insensitive(self):
        self.assertTrue(check_answer("  GIT INIT  ", "git init"))

    def test_wrong_answer(self):
        self.assertFalse(check_answer("git commit", "git init"))

    @patch("builtins.input", side_effect=["git init", "wrong answer"])
    def test_run_quiz_scoring(self, mock_input):
        sample_questions = [
            {"question": "Q1?", "answer": "git init"},
            {"question": "Q2?", "answer": ".gitignore"}
        ]
        score = run_quiz(sample_questions)
        self.assertEqual(score, 1)

if __name__ == "__main__":
    unittest.main()
