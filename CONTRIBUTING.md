# Contributing to Smart Budgeting App

First off, thank you for considering contributing to Smart Budgeting App! It's people like you that make this project such a great tool.

## Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates. When you create a bug report, include as many details as possible:

- **Use a clear and descriptive title**
- **Describe the exact steps to reproduce the problem**
- **Provide specific examples**
- **Describe the behavior you observed and what you expected**
- **Include screenshots if possible**
- **Note your environment** (OS, Python version, Node version, etc.)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Use a clear and descriptive title**
- **Provide a detailed description of the proposed enhancement**
- **Explain why this enhancement would be useful**
- **List any similar features in other applications**

### Pull Requests

1. **Fork the repository** and create your branch from `main`
2. **Follow the coding standards** outlined below
3. **Write tests** for your changes
4. **Ensure all tests pass** before submitting
5. **Update documentation** as needed
6. **Write a clear commit message** following our commit conventions

## Development Setup

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
pre-commit install
```

### Frontend Setup

```bash
cd frontend
npm install
```

### Running Tests

```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm test
```

## Coding Standards

### Python (Backend)

- Follow [PEP 8](https://pep8.org/) style guide
- Use [Black](https://github.com/psf/black) for code formatting
- Use [isort](https://pycqa.github.io/isort/) for import sorting
- Add type hints to all functions
- Write docstrings for all public functions and classes
- Maintain test coverage above 80%

```python
def calculate_total(expenses: List[Expense]) -> float:
    """
    Calculate the total amount from a list of expenses.

    Args:
        expenses: List of Expense objects

    Returns:
        Total amount as float
    """
    return sum(expense.amount for expense in expenses)
```

### TypeScript/React (Frontend)

- Follow [Airbnb Style Guide](https://github.com/airbnb/javascript)
- Use functional components with hooks
- Use TypeScript for type safety
- Follow component naming conventions
- Write tests for all components

```typescript
interface ExpenseCardProps {
  expense: Expense;
  onEdit: (id: string) => void;
  onDelete: (id: string) => void;
}

export const ExpenseCard: React.FC<ExpenseCardProps> = ({
  expense,
  onEdit,
  onDelete
}) => {
  // Component implementation
};
```

## Git Commit Messages

- Use the present tense ("Add feature" not "Added feature")
- Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters or less
- Reference issues and pull requests after the first line

### Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

Types:
- `feat`: A new feature
- `fix`: A bug fix
- `docs`: Documentation only changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

Examples:
```
feat(expenses): add CSV export functionality

Implement CSV export feature for expenses with date range filtering.
Includes unit tests and documentation updates.

Closes #123
```

## Project Structure

```
smart-budgeting-app/
├── backend/
│   ├── app/
│   │   ├── models/      # Database models
│   │   ├── routes/      # API endpoints
│   │   ├── services/    # Business logic
│   │   ├── middleware/  # Custom middleware
│   │   └── utils/       # Utility functions
│   └── tests/           # Backend tests
│
└── frontend/
    ├── src/
    │   ├── app/         # Next.js pages
    │   ├── components/  # React components
    │   ├── lib/         # Utilities and API
    │   └── __tests__/   # Frontend tests
    └── e2e/             # E2E tests
```

## Testing Guidelines

### Backend Testing

- Write unit tests for all business logic
- Write integration tests for API endpoints
- Use pytest fixtures for test data
- Mock external dependencies
- Aim for 80%+ code coverage

### Frontend Testing

- Write unit tests for components
- Write integration tests for user flows
- Use React Testing Library
- Write E2E tests with Playwright
- Test accessibility with axe-core

## Documentation

- Update README.md if you change functionality
- Document all public APIs
- Add inline comments for complex logic
- Update CHANGELOG.md for notable changes

## Review Process

1. All submissions require review
2. We use GitHub pull requests for this purpose
3. Reviewers will check:
   - Code quality and style
   - Test coverage
   - Documentation updates
   - Breaking changes

## Release Process

1. Update version in package.json and __init__.py
2. Update CHANGELOG.md
3. Create a pull request to main
4. After approval, create a release tag
5. GitHub Actions will handle deployment

## Getting Help

- Check existing [documentation](README.md)
- Look through [existing issues](https://github.com/yourusername/smart-budgeting-app/issues)
- Ask questions in [discussions](https://github.com/yourusername/smart-budgeting-app/discussions)

## Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Project documentation

Thank you for your contributions!
