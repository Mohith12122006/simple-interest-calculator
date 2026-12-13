# Contributing

Thank you for your interest in contributing to the Simple Interest Calculator.

## Code of Conduct

By participating in this project, you agree to follow our [Code of Conduct](CODE_OF_CONDUCT.md).

## Ways to Contribute

You can contribute by:

- Reporting bugs and unexpected behavior
- Suggesting improvements or new features
- Improving documentation
- Fixing bugs or implementing requested features
- Adding or improving tests

## Getting Started

### Prerequisites

- Python 3.6 or newer
- Git

The project has no third-party dependencies.

### Clone the Repository

```sh
git clone https://github.com/Mohith12122006/simple-interest-calculator.git
cd simple-interest-calculator
```

### Run the Calculator

```sh
python3 simple_interest.py
```

Enter the principal, annual interest rate as a percentage, and time in years.
For example:

```text
Principal: 1000
Annual interest rate: 5
Time: 2
Simple interest: 100.00
Total amount: 1100.00
```

## Development Workflow

1. Create a branch from `main`:

```sh
git checkout main
git pull origin main
git checkout -b descriptive-branch-name
```

2. Make your changes in small, focused commits.
3. Run the calculator and manually verify the affected behavior.
4. Test valid inputs, invalid text, negative values, non-finite values, and overflow cases when your change affects input handling or calculations.
5. Push your branch and open a pull request against `main`.

## Pull Request Guidelines

Before submitting a pull request:

- Keep the change focused on one issue or feature.
- Follow the existing Python style and keep the code readable.
- Update `README.md` when behavior or usage changes.
- Include a clear description of the problem and your solution.
- Describe how you tested the change.
- Add or update automated tests if a test suite is introduced or relevant.

Use the pull request description to include:

- The motivation for the change
- A summary of the implementation
- Any examples or edge cases tested
- Any remaining limitations or follow-up work

## Reporting Issues

Use GitHub Issues to report bugs or request features. Include:

- A clear, descriptive title
- Steps to reproduce the problem
- Expected behavior
- Actual behavior
- Your Python version and operating system
- Relevant example input and output

For security concerns or other sensitive matters, contact the repository maintainer directly through GitHub rather than posting publicly.
