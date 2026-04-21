import random
import urllib.request
import json
import html

# API URL for fetching trivia questions from Open Trivia Database
API_URL = "https://opentdb.com/api.php?amount=50&type=multiple"

def fetch_questions():
    """Fetch quiz questions from internet API"""
    try:
        print("\n📥 Fetching questions from the internet...")
        with urllib.request.urlopen(API_URL, timeout=10) as response:
            data = json.loads(response.read().decode())
        
        if data["response_code"] != 0:
            print("❌ Error fetching questions. Using fallback questions.")
            return get_fallback_questions()
        
        questions = []
        for item in data["results"]:
            # Get correct and incorrect answers
            options = item["incorrect_answers"] + [item["correct_answer"]]
            random.shuffle(options)
            
            # Decode HTML entities
            question = html.unescape(item["question"])
            options = [html.unescape(opt) for opt in options]
            
            # Find correct answer letter
            correct_letter = chr(65 + options.index(html.unescape(item["correct_answer"])))
            
            questions.append({
                "question": question,
                "options": [f"{chr(65+i)}) {opt}" for i, opt in enumerate(options)],
                "answer": correct_letter
            })
        
        print("✅ Questions loaded successfully!\n")
        return questions
        
    except Exception as e:
        print(f"⚠️  Network error: {e}")
        print("Using fallback questions instead.\n")
        return get_fallback_questions()

def get_fallback_questions():
    """Fallback questions in case internet is unavailable"""
    return [
        {
            "question": "What is the capital of France?",
            "options": ["A) London", "B) Berlin", "C) Paris", "D) Madrid"],
            "answer": "C"
        },
        {
            "question": "What is 2 + 2?",
            "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
            "answer": "B"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["A) Venus", "B) Mars", "C) Jupiter", "D) Saturn"],
            "answer": "B"
        },
        {
            "question": "What is the largest ocean on Earth?",
            "options": ["A) Atlantic", "B) Indian", "C) Arctic", "D) Pacific"],
            "answer": "D"
        },
        {
            "question": "Who wrote 'Romeo and Juliet'?",
            "options": ["A) Jane Austen", "B) William Shakespeare", "C) Charles Dickens", "D) Mark Twain"],
            "answer": "B"
        },
        {
            "question": "What is the chemical symbol for Gold?",
            "options": ["A) Gd", "B) Go", "C) Au", "D) Ag"],
            "answer": "C"
        },
        {
            "question": "In what year did the Titanic sink?",
            "options": ["A) 1912", "B) 1920", "C) 1905", "D) 1915"],
            "answer": "A"
        },
        {
            "question": "Which animal is the fastest land animal?",
            "options": ["A) Lion", "B) Cheetah", "C) Gazelle", "D) Greyhound"],
            "answer": "B"
        },
        {
            "question": "What is the smallest prime number?",
            "options": ["A) 0", "B) 1", "C) 2", "D) 3"],
            "answer": "C"
        },
        {
            "question": "Which country is home to the Eiffel Tower?",
            "options": ["A) Italy", "B) Germany", "C) France", "D) Spain"],
            "answer": "C"
        }
    ]

def play_quiz():
    print("=" * 50)
    print("🎓 WELCOME TO THE QUIZ GAME 🎓")
    print("=" * 50)
    print("Answer multiple choice questions and test your knowledge!")
    
    # Fetch questions from internet
    questions = fetch_questions()
    
    score = 0
    total = len(questions)
    
    # Shuffle questions
    random.shuffle(questions)
    
    for i, q in enumerate(questions, 1):
        print(f"\n📝 Question {i}/{total}: {q['question']}")
        for option in q['options']:
            print(f"   {option}")
        
        while True:
            answer = input("\nYour answer (A/B/C/D): ").upper()
            if answer in ['A', 'B', 'C', 'D']:
                break
            print("❌ Invalid input! Please enter A, B, C, or D.")
        
        if answer == q['answer']:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! The correct answer is {q['answer']}")
    
    # Show results
    print("\n" + "=" * 50)
    print("🎮 GAME OVER!")
    print("=" * 50)
    print(f"📊 Your Score: {score}/{total}")
    percentage = (score / total) * 100
    print(f"📈 Percentage: {percentage:.1f}%")
    
    if percentage == 100:
        print("🏆 PERFECT SCORE! You're a genius!")
    elif percentage >= 80:
        print("🥇 Great job! Excellent performance!")
    elif percentage >= 60:
        print("🥈 Good effort! You did well!")
    elif percentage >= 40:
        print("🥉 Not bad! Keep practicing!")
    else:
        print("📚 Keep learning! Try again!")

if __name__ == "__main__":
    play_quiz()
