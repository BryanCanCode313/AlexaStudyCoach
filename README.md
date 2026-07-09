# Alexa Study Coach

A Python-based quiz application that helps you study with randomized questions and instant feedback.

## Features

- **Random Question Selection**: Shuffles questions for variety
- **Multiple Choice Format**: Choose from multiple answer options
- **Instant Feedback**: Get immediate feedback on your answers with explanations
- **Score Tracking**: Tracks your quiz performance
- **Up to 5 Questions**: Each session contains up to 5 questions

## Project Structure

- `main.py` - Main quiz application
- `database.py` - Database utilities for loading questions and scores
- `questions.json` - Quiz questions and answers
- `scores.json` - User scores history
- `quiz.py` - Quiz module (extensible)
- `score.py` - Score management module (extensible)

## How to Use

1. **Install Requirements** (if needed):
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Quiz**:
   ```bash
   python main.py
   ```

3. **Answer Questions**:
   - Enter the number (1, 2, 3, or 4) corresponding to your answer
   - Press Enter to submit

## Requirements

- Python 3.x
- No external dependencies required (uses only standard library)

## License

MIT License
