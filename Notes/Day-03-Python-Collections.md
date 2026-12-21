# Day 3 – Python Fundamentals Part 3: Collections

## Topics Covered

Today I learned about the four important Python collections:

1. Lists
2. Tuples
3. Sets
4. Dictionaries

---

## 1. Lists

A List is an ordered collection of elements.

### Key Features
- Uses square brackets `[]`.
- Allows duplicate values.
- Mutable (can be modified).
- Supports indexing.

### Example

```python
languages = ["Python", "Java", "JavaScript", "Go", "AWS"]

print(languages[0])
print(languages[-1])

languages.append("Docker")
languages.remove("Java")

print(languages)
```

### Important Methods

| Method | Purpose |
|---|---|
| `append()` | Adds an element |
| `remove()` | Removes an element |
| `len()` | Returns the number of elements |

---

## 2. Tuples

A Tuple is an ordered collection that cannot be modified after creation.

### Key Features
- Uses parentheses `()`.
- Allows duplicate values.
- Immutable (cannot be modified).
- Supports indexing.

### Example

```python
languages = ("AWS", "Azure", "GCP", "Alibaba")

print(languages[0])
print(languages[-1])
print(len(languages))
```

### Important Point

Unlike lists, tuples do not allow direct addition, removal, or modification of elements.

---

## 3. Sets

A Set is a collection of unique elements.

### Key Features
- Uses curly braces `{}`.
- Does not allow duplicate values.
- Unordered collection.
- Mutable (can add or remove elements).

### Example

```python
clouds = {"AWS", "Azure", "GCP", "AWS"}

print(clouds)

clouds.add("Terraform")
print(clouds)
```

### Important Methods

| Method | Purpose |
|---|---|
| `add()` | Adds an element |
| `remove()` | Removes an element |
| `len()` | Returns the number of elements |

### Important Point

Duplicate values are automatically removed from a set. Set element order is not guaranteed.

---

## 4. Dictionaries

A Dictionary stores information in key-value pairs.

### Key Features
- Uses curly braces `{}`.
- Stores data as key-value pairs.
- Keys must be unique.
- Mutable (can add, update, and remove values).

### Example

```python
devops_engineer = {
    "name": "Mallikarjuna",
    "role": "DevOps Engineer",
    "skills": ["Jenkins", "Docker", "Kubernetes"]
}

print(devops_engineer["name"])
print(devops_engineer["role"])
print(devops_engineer["skills"])
```

### Adding and Updating Values

```python
employee = {
    "name": "Mallikarjuna",
    "role": "Java Developer"
}

employee["role"] = "DevOps Engineer"
employee["experience"] = 4

print(employee)
```

### Important Methods

| Method | Purpose |
|---|---|
| `keys()` | Returns all keys |
| `values()` | Returns all values |
| `items()` | Returns key-value pairs |
| `update()` | Updates dictionary values |
| `len()` | Returns the number of key-value pairs |

---

## 5. Comparison of Python Collections

| Feature | List | Tuple | Set | Dictionary |
|---|---|---|---|---|
| Syntax | `[]` | `()` | `{}` | `{key: value}` |
| Ordered | Yes | Yes | No | Yes |
| Mutable | Yes | No | Yes | Yes |
| Duplicates | Allowed | Allowed | Not allowed | Keys must be unique |
| Indexing | Yes | Yes | No | Access by key |

---

## 6. Practical Exercises Completed

- Created and modified lists.
- Accessed tuple elements using positive and negative indexing.
- Added elements to sets and removed duplicates.
- Created dictionaries using key-value pairs.
- Updated existing dictionary values.
- Added new dictionary entries.
- Used `len()` to count collection elements.

## 7. Revision Quiz

Completed a 5-question revision quiz.

**Score: 4.5/5**

Topics tested:
- Tuple immutability.
- List operations.
- Set duplicate removal.
- Dictionary updates.
- Choosing the correct collection.

---

## 🏆 Outcome

Successfully completed Python Fundamentals Part 3. Learned and practised Lists, Tuples, Sets, and Dictionaries with hands-on Python exercises.

**Day 3 Status: COMPLETED** ✅
