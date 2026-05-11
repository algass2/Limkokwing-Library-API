import asyncio
from datetime import datetime, timedelta
from typing import List, Dict, Any

# Mock Database
LIBRARY_CATALOG: List[Dict[str, Any]] = [
    {"id": 1, "title": "Digital Graphics", "author": "Lim", "available": True},
    {"id": 2, "title": "Python for Beginners", "author": "S. Kamara", "available": True}
]

async def search_books(query: str) -> List[Dict[str, Any]]:
    """Simulates searching for a book with a small delay."""
    print(f"Searching for: '{query}'...")
    await asyncio.sleep(1)  # Simulate network latency
    results = [b for b in LIBRARY_CATALOG if query.lower() in b['title'].lower()]
    return results

async def borrow_book(book_id: int, user: str) -> str:
    """Simulates borrowing a book asynchronously."""
    await asyncio.sleep(1.5)  # Simulate database processing
    for book in LIBRARY_CATALOG:
        if book["id"] == book_id:
            if book["available"]:
                book["available"] = False
                due_date = datetime.now() + timedelta(days=14)
                return f"SUCCESS: {user} borrowed '{book['title']}'. Due: {due_date.strftime('%Y-%m-%d')}"
            return f"FAILED: '{book['title']}' is already out."
    return "ERROR: Book ID not found."

async def main():
    # Simulating multiple users accessing the system at once
    print("--- Limkokwing Library API System ---")
    tasks = [
        search_books("Python"),
        borrow_book(1, "Student_01"),
        borrow_book(1, "Student_02") # Attempting simultaneous borrow
    ]
    
    results = await asyncio.gather(*tasks)
    for res in results:
        print(res)

if __name__ == "__main__":
    asyncio.run(main())