# 📝 CODE COMMENTS GUIDE - How to Read & Write Comments

This guide explains the commenting structure used throughout the Document Intelligence Platform.

---

## 🎯 Overview of Comments

The project uses comprehensive comments following these patterns:

1. **File-level comments** - What the file does
2. **Class/Function comments** - Purpose and usage
3. **Inline comments** - Why (not what) the code does something
4. **Section comments** - Grouping related code
5. **Type comments** - Explaining TypeScript/Python types

---

## 📂 Backend Comments (Python)

### File-Level Comments

```python
"""
===========================================
MODELS - Database Schema Definition
===========================================

This file defines the core database models...

Models Defined:
1. Book - Core book data model
2. (Add other models)

Author: Document Intelligence Team
Version: 1.0
"""
```

**What it includes:**
- File title with equals signs
- Purpose explanation
- What's defined in file
- Author and version

### Class Docstrings

```python
class Book(models.Model):
    """
    Book Model - Stores complete book metadata.
    
    This model represents a single book in the system. 
    It stores both metadata (title, author, rating) 
    and AI-generated content (summary, genre).
    
    Attributes:
        title (str): Name of the book (max 500 chars)
        author (str): Author(s) of the book
        ...
    
    Meta Options:
        - ordering: Default sort by newest first
        - indexes: Optimized queries
    
    Usage Example:
        >>> book = Book.objects.create(
        ...     title="Python for Beginners",
        ...     author="John Smith",
        ... )
    """
```

**What it includes:**
- What the model does
- Detailed explanation
- All attributes listed
- Meta options explained
- Usage example

### Field Comments

```python
title = models.CharField(
    max_length=500,
    help_text="Title of the book (required)",
    db_index=True  # Index for faster searches
)
```

**What it includes:**
- help_text explains the field
- Inline comment explains db_index

### Method Comments

```python
def get_rating_stars(self):
    """
    Convert numeric rating to star representation.
    
    Returns:
        str: Rating as stars (e.g., "★★★★☆" for 4 out of 5)
    
    Example:
        >>> book.rating = 4.5
        >>> book.get_rating_stars()
        '★★★★☆'
    """
    filled_stars = int(self.rating)
    empty_stars = 5 - filled_stars
    return "★" * filled_stars + "☆" * empty_stars
```

**What it includes:**
- What it does
- Parameters (if any)
- Return value with type
- Usage example

### Inline Comments

```python
def save(self, *args, **kwargs):
    """Override save method for custom processing."""
    # Trim whitespace from text fields
    self.title = self.title.strip() if self.title else self.title
    
    # Call parent save method
    super().save(*args, **kwargs)
```

**What it includes:**
- Comments before tricky sections
- Explains WHY not WHAT
- One sentence, clear

---

## 🎨 Frontend Comments (TypeScript/React)

### File-Level Comments

```typescript
/**
 * ===========================================
 * API UTILITIES - Frontend Data Layer
 * ===========================================
 * 
 * This file provides all API communication...
 * 
 * Responsibilities:
 * 1. Centralized Axios configuration
 * 2. Type-safe API endpoints
 * 3. Request/response interceptors
 * 
 * Author: Frontend Team
 * Version: 1.0
 */
```

**What it includes:**
- Title with equals signs
- Purpose
- Key responsibilities
- Author and version

### Interface/Type Comments

```typescript
/**
 * Book Interface - Represents a single book
 * 
 * Properties:
 * - id: Unique identifier from database
 * - title: Book title/name
 * - author: Book author(s)
 * - rating: Star rating (0-5)
 * - reviews: Number of reviews
 * 
 * Example:
 * {
 *   id: 1,
 *   title: "Python for Beginners",
 *   author: "John Smith",
 *   rating: 4.5,
 * }
 */
export interface Book {
  id: number;
  title: string;
  author: string;
  rating: number;
  reviews: number;
}
```

**What it includes:**
- What it represents
- All properties listed
- What each property means
- Example data

### Function Comments

```typescript
/**
 * GET /api/books/
 * Fetch all books with pagination and optional search
 * 
 * Parameters:
 * - page: Page number (1-based), default = 1
 * - search: Optional search query
 * 
 * Returns: BookListResponse with paginated books
 * 
 * Usage:
 * const books = await getBooks(1)
 * const searched = await getBooks(1, 'Python')
 */
export async function getBooks(
  page: number = 1,
  search?: string
): Promise<BookListResponse>
```

**What it includes:**
- What the function does
- API endpoint (if API call)
- Parameters with types
- Return type
- Usage examples

### State Comments

```typescript
/**
 * messages: Array of all messages in conversation
 * Includes both user questions and AI responses
 * New messages appended as conversation progresses
 */
const [messages, setMessages] = useState<Message[]>([]);

/**
 * query: Current text in input field
 * Updated as user types
 * Cleared after submission
 */
const [query, setQuery] = useState('');
```

**What it includes:**
- What the state variable holds
- What type of data
- How it's used

### Event Handler Comments

```typescript
/**
 * Handle Chat Form Submission
 * 
 * Purpose:
 * - Submit user question to RAG system
 * - Get AI answer with source attribution
 * - Add messages to history
 * 
 * Flow:
 * 1. Prevent default form submission
 * 2. Validate query is not empty
 * 3. Add user message to history
 * 4. Call RAG API
 * 5. Add AI response to history
 */
const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
```

**What it includes:**
- What event triggered it
- Purpose of handler
- Flow/steps
- Key actions

### Section Comments

```typescript
// ==========================================
// 1. STATE DECLARATIONS
// ==========================================

const [books, setBooks] = useState<Book[]>([]);
const [loading, setLoading] = useState(true);

// ==========================================
// 2. SIDE EFFECTS (useEffect Hooks)
// ==========================================

useEffect(() => {
  // Fetch books...
}, [page, search]);

// ==========================================
// 3. EVENT HANDLERS
// ==========================================

const handleSearch = (e) => {
  // Handle search...
}
```

**What it includes:**
- Major section headers
- Grouped related code
- Easy navigation

---

## 📋 Comment Checklist

When writing comments, include:

### For Files
- [ ] File title with equals signs
- [ ] Purpose/description
- [ ] What's defined/exported
- [ ] Author/version info

### For Classes/Interfaces
- [ ] What it represents
- [ ] Key properties/methods
- [ ] Usage examples
- [ ] Related files/dependencies

### For Functions
- [ ] Purpose
- [ ] Parameters (name, type, description)
- [ ] Return value (type, what it contains)
- [ ] Usage examples
- [ ] Possible exceptions/errors

### For Variables/State
- [ ] What it stores
- [ ] Data type
- [ ] When it's used
- [ ] How it changes

### For Complex Logic
- [ ] Why this approach
- [ ] Alternative approaches
- [ ] Performance implications
- [ ] Edge cases handled

---

## 🔍 Reading Commented Code

### Step 1: Understand Purpose
- Read the file-level comment
- Understand what this file/component does

### Step 2: Understand Structure
- Scan section comments
- Find relevant section for your task
- Read class/function comments

### Step 3: Understand Implementation
- Read inline comments
- Trace the flow
- Check usage examples

### Step 4: Find Details
- Look at type comments
- Check parameter descriptions
- Review error handling

---

## ✍️ Writing Good Comments

### DO
```typescript
// ✓ GOOD - Explains WHY, not WHAT
// Use pagination to avoid loading all books at once
// This improves performance for large datasets
const itemsPerPage = 20;

// ✓ GOOD - Clear and concise
// Convert rating to star emoji representation
const stars = "★" * rating + "☆" * (5 - rating);

// ✓ GOOD - Explains the purpose
// Check if book is highly rated for badge display
const isHighlyRated = rating >= 4.0;
```

### DON'T
```typescript
// ✗ BAD - Obvious what code does, adds no value
// Set page to 1
setPage(1);

// ✗ BAD - Too verbose
// This variable stores the total number of items that can be displayed
// on each page which is used for pagination calculations
const itemsPerPage = 20;

// ✗ BAD - No context or purpose
// Do rating thing
const x = calculateRating(book);
```

---

## 📚 Comment Styles Used

### Block Comments (Top of file)
```
"""
===========================================
TITLE
===========================================

Full description...
"""
```

### JSDoc Comments (Functions)
```typescript
/**
 * Description
 * 
 * @param name - Description
 * @returns Description
 */
```

### Section Comments (Organization)
```
// ==========================================
// 1. SECTION NAME
// ==========================================
```

### Inline Comments (Explain WHY)
```
// Explanation of why this line is needed
code_line()
```

### Type Comments (Explain data)
```python
# Variable: str - Description
variable = "value"
```

---

## 🎓 Examples by Category

### State Comments

```python
# Bad
self.books = []  # List of books

# Good
self.books = []  # Cache of fetched books, refreshed on page change
```

### Configuration Comments

```python
# Bad
API_TIMEOUT = 30000  # Milliseconds

# Good
# Request timeout in milliseconds (30 seconds)
# Increase this if backend server is slow
API_TIMEOUT = 30000
```

### Error Handling Comments

```python
# Bad
except Exception as e:
    raise

# Good
except ValueError as e:
    # Re-raise as ApiError with HTTP status code
    # This makes error handling consistent across API
    raise ApiError(400, "Invalid request data")
```

### Complex Algorithm Comments

```python
# Bad
if len(books) > 10:
    books = books[:10]

# Good
# Limit results to top 10 most relevant books
# This balances quality (best results) vs speed (fewer results to display)
if len(books) > 10:
    books = books[:10]
```

---

## 🚀 Using Comments for Learning

### To Understand How API Works

1. Read `frontend/lib/api.ts` file comment
2. Check type definitions for each endpoint
3. Read function documentation with examples
4. Look at interceptor comments

### To Understand Components

1. Read component docstring
2. Check state comments
3. Trace event handler comments
4. Read render section comments

### To Understand Data Flow

1. Read model docstring (backend)
2. Read serializer docstring (backend)
3. Read API function docs (frontend)
4. Read component docs (frontend)

---

## 📝 Comment Template for New Code

### For New Component
```typescript
/**
 * ===========================================
 * COMPONENT NAME
 * ===========================================
 * 
 * Purpose: What this component does
 * 
 * Features:
 * - Feature 1
 * - Feature 2
 * 
 * Props:
 * - propName: Type - Description
 * 
 * State:
 * - stateName: Type - Description
 * 
 * API Calls:
 * - functionName: What it does
 * 
 * Author: Your Name
 * Version: 1.0
 */

export default function ComponentName(props: Props) {
  // ==========================================
  // 1. STATE
  // ==========================================
  const [state, setState] = useState();

  // ==========================================
  // 2. EFFECTS
  // ==========================================
  useEffect(() => {}, []);

  // ==========================================
  // 3. HANDLERS
  // ==========================================
  const handleEvent = () => {};

  // ==========================================
  // 4. RENDER
  // ==========================================
  return <div>Content</div>;
}
```

### For New Function
```typescript
/**
 * Function name - Brief description
 * 
 * What it does: Detailed explanation
 * 
 * Parameters:
 * - param1: Type - Description
 * - param2: Type - Description
 * 
 * Returns: Type - Description
 * 
 * Usage:
 * const result = functionName(param1, param2)
 * 
 * Throws: ErrorType - When X happens
 */
export function functionName(param1: Type, param2: Type): ReturnType {
  // Implementation
}
```

---

## ✅ When You've Finished

Your code should have:
- [ ] File-level purpose comment
- [ ] Class/function docstrings
- [ ] Inline comments explaining complex logic
- [ ] Type documentation for interfaces
- [ ] Usage examples in docstrings
- [ ] Parameter descriptions
- [ ] Return value descriptions
- [ ] Section organization comments

---

## 📚 Resources

- **This File** - Comment style guide
- **`backend/django_app/models.py`** - Python comment examples
- **`backend/django_app/serializers.py`** - Python class documentation
- **`frontend/lib/api.ts`** - TypeScript comment examples
- **`frontend/components/Dashboard.tsx`** - React component examples
- **`frontend/components/QnA.tsx`** - Complex component example

---

**All files in this project follow these comment patterns!**

**When in doubt, look at existing code and follow the same style.**

---

Created with ❤️ by Document Intelligence Team
