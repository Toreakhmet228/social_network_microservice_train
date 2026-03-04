# Contributing to Discord Clone

Thank you for your interest in contributing! This document outlines the process and guidelines.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Making Changes](#making-changes)
- [Submitting Changes](#submitting-changes)
- [Coding Standards](#coding-standards)
- [Testing](#testing)

---

## Code of Conduct

This project is committed to providing a welcoming and inclusive environment for all contributors.

**Expected Behavior:**
- Use welcoming and inclusive language
- Be respectful of differing opinions and experiences
- Accept constructive criticism gracefully
- Focus on what is best for the community

**Unacceptable Behavior:**
- Harassment, discrimination, or derogatory comments
- Publishing private information without consent
- Deliberate intimidation or threats
- Any other conduct considered unprofessional

Violations should be reported to the project maintainers.

---

## Getting Started

### Prerequisites
- Python 3.11+
- Node.js 18+
- Docker and Docker Compose
- Git

### Fork and Clone

1. **Fork the repository**
   - Click the "Fork" button on GitHub
   
2. **Clone your fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/discord-clone.git
   cd discord-clone
   ```

3. **Add upstream remote**
   ```bash
   git remote add upstream https://github.com/ORIGINAL_OWNER/discord-clone.git
   ```

---

## Development Setup

### Option 1: Docker (Recommended)

```bash
# Create environment file
cp .env.example .env.dev

# Build and start services
docker-compose up --build

# Services are now running on their respective ports
```

### Option 2: Local Development

#### Backend Setup
```bash
cd backend/auth-micorserivices
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

#### Frontend Setup
```bash
cd frontend/salamat_project
npm install
npm run dev
```

---

## Making Changes

### 1. Create a Feature Branch

```bash
# Update main branch
git fetch upstream
git checkout main
git merge upstream/main

# Create feature branch
git checkout -b feature/feature-name
```

Branch naming conventions:
- `feature/short-description` - New features
- `fix/short-description` - Bug fixes
- `docs/short-description` - Documentation
- `refactor/short-description` - Code refactoring
- `test/short-description` - Tests

### 2. Make Your Changes

**Backend Changes:**
- Follow Python PEP 8 style guide
- Use type hints
- Write docstrings
- Add tests for new features

**Frontend Changes:**
- Use Vue 3 Composition API
- Follow existing code structure
- Use TypeScript for type safety
- Write descriptive component names

### 3. Commit Messages

Write clear, descriptive commit messages:

```
[TYPE] Short description (50 chars max)

Longer explanation if needed (72 chars max per line)

- List specific changes
- One item per line

Closes #123
```

Types:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation
- `refactor:` - Code refactoring
- `test:` - Tests
- `chore:` - Build/dependency changes

Example:
```
feat: Add message reactions emoji picker

- Implement emoji picker component
- Add reaction storage in database
- Update message display with reactions

Closes #456
```

---

## Submitting Changes

### 1. Push Your Branch

```bash
git push origin feature/feature-name
```

### 2. Create Pull Request

On GitHub:
1. Go to your fork
2. Click "New Pull Request"
3. Select your feature branch
4. Fill in the PR template
5. Submit

### PR Title Format
```
[COMPONENT] Brief description

Example: [Frontend] Add emoji reactions to messages
```

### PR Description Template

```markdown
## Description
Brief description of the changes.

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Related Issues
Closes #123

## Changes Made
- List of specific changes
- One per line

## Testing
How to test the changes:
1. Step 1
2. Step 2
3. Step 3

## Screenshots (if applicable)
Include screenshots for UI changes

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Comments added for clarity
- [ ] Tests written/updated
- [ ] Documentation updated
- [ ] No new warnings generated
```

### 3. Respond to Reviews

- Be receptive to feedback
- Request clarification if needed
- Make requested changes
- Re-request review after updates

---

## Coding Standards

### Python Backend

**Style Guide:** PEP 8

```python
# Type hints required
from typing import Optional, List

def get_user(user_id: int) -> Optional[User]:
    """Get user by ID.
    
    Args:
        user_id: The user's ID
        
    Returns:
        User object or None if not found
    """
    return db.query(User).filter(User.id == user_id).first()

# Class names: PascalCase
class UserService:
    pass

# Function/variable names: snake_case
def send_email():
    pass
```

### TypeScript Frontend

```typescript
// Use strict typing
interface User {
  id: number
  name: string
  email: string
}

// Use const for functions
const getUserProfile = (userId: number): Promise<User> => {
  return fetchAPI(`/profile/${userId}`)
}

// Component naming: PascalCase
const UserCard: Vue.Component = {
  // ...
}
```

### Git Commits

- Keep commits small and focused
- One logical change per commit
- Write descriptive commit messages
- Use imperative mood ("add feature" not "added feature")

### Comments and Documentation

**Python:**
```python
def calculate_score(data: Dict[str, Any]) -> float:
    """Calculate user engagement score.
    
    Args:
        data: User engagement metrics
        
    Returns:
        Normalized score between 0 and 100
        
    Raises:
        ValueError: If data is malformed
    """
```

**TypeScript:**
```typescript
/**
 * Format date for display
 * @param date - The date to format
 * @returns Formatted date string (MM/DD/YYYY)
 */
const formatDate = (date: Date): string => {
  return new Intl.DateTimeFormat('en-US').format(date)
}
```

---

## Testing

### Running Tests

```bash
# Backend tests
cd backend/auth-micorserivices
pytest

# Frontend tests
cd frontend/salamat_project
npm run test
```

### Writing Tests

**Backend (pytest):**
```python
def test_user_registration():
    """Test user registration flow."""
    response = client.post("/auth/register", json={
        "name": "Test User",
        "email": "test@example.com",
        "password": "password123"
    })
    assert response.status_code == 201
    assert response.json()["message"] == "Check your email"

def test_invalid_email():
    """Test registration with invalid email."""
    response = client.post("/auth/register", json={
        "name": "Test User",
        "email": "invalid-email",
        "password": "password123"
    })
    assert response.status_code == 422
```

**Frontend (Vitest/Jest):**
```typescript
import { describe, it, expect } from 'vitest'
import UserCard from '@/components/UserCard.vue'

describe('UserCard Component', () => {
  it('displays user information correctly', () => {
    const user = { id: 1, name: 'John', email: 'john@example.com' }
    const wrapper = mount(UserCard, { props: { user } })
    expect(wrapper.text()).toContain('John')
  })
  
  it('emits add-friend event', async () => {
    const wrapper = mount(UserCard, { props: { user } })
    await wrapper.find('.add-btn').trigger('click')
    expect(wrapper.emitted()['add-friend']).toBeTruthy()
  })
})
```

---

## Documentation Contributions

### Updating Documentation

1. **README.md** - Overview and quick start
2. **INSTALLATION.md** - Setup instructions
3. **BACKEND_API.md** - API documentation
4. **FRONTEND_IMPROVEMENTS.md** - UI/UX features
5. Inline code comments

### Documentation Style

- Use clear, simple language
- Include examples where helpful
- Keep sections concise
- Update when code changes

---

## Performance Considerations

### Backend
- Avoid N+1 queries
- Use database indexing
- Implement caching appropriately
- Write efficient SQL

### Frontend
- Minimize bundle size
- Optimize re-renders
- Use lazy loading
- Cache API responses

---

## Security Guidelines

- Never commit secrets or credentials
- Validate all user inputs
- Use parameterized queries (SQLAlchemy handles this)
- Sanitize frontend input
- Follow OWASP guidelines
- Report security issues privately

---

## Need Help?

- **Questions?** Open a Discussion on GitHub
- **Issues?** Check existing issues first
- **Got stuck?** Comment on relevant issues
- **Want to discuss?** Join our Discord server (when available)

---

## Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes for significant contributions
- GitHub contributors page

---

## License

By contributing, you agree that your contributions will be licensed under the project's MIT License.

---

**Thank you for contributing! Together we build amazing software. 🚀**

Last Updated: February 3, 2026
