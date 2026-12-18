# Contributing to ID Scanning System

Thank you for your interest in contributing to the ID Scanning System! This document provides guidelines and instructions for contributing.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/bunnyhp/id-scanning-system.git`
3. Create a new branch: `git checkout -b feature/your-feature-name`
4. Make your changes
5. Test your changes
6. Submit a pull request

## Development Setup

1. Install dependencies:
```bash
cd backend
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

3. Initialize the database:
```bash
python database/init_db.py
```

4. Run the development server:
```bash
cd backend
uvicorn app.main:app --reload
```

## Code Style

- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and small
- Add comments for complex logic

## Testing

- Write tests for new features
- Ensure all tests pass before submitting
- Run tests with: `pytest tests/`

## Pull Request Process

1. Update the README.md if needed
2. Update documentation for new features
3. Ensure your code follows the project's style guidelines
4. Make sure all tests pass
5. Submit your pull request with a clear description

## Reporting Issues

When reporting issues, please include:
- Description of the issue
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment details (OS, Python version, etc.)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

