from flask import Flask, render_template, request, redirect, url_for

# Initialize the Flask application
app = Flask(__name__)

# --- Mock Database ---
# In a real application, this data would come from a database.
# For this example, we'll use a simple list of dictionaries.
books_db = [
    {
        "id": 1,
        "title": "The Hitchhiker's Guide to the Galaxy",
        "author": "Douglas Adams",
        "genre": "Sci-Fi"
    },
    {
        "id": 2,
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "genre": "Romance"
    },
    {
        "id": 3,
        "title": "1984",
        "author": "George Orwell",
        "genre": "Dystopian"
    },
    {
        "id": 4,
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "genre": "Classic"
    },
    {
        "id": 5,
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "genre": "Classic"
    }
]

# --- ROUTES ---

@app.route('/')
def home():
    """Renders the homepage which displays all books."""
    return render_template('index.html', books=books_db)

@app.route('/book/<int:book_id>')
def book_detail(book_id):
    """
    Handles variable URL paths.
    Displays details for a specific book based on its ID.
    Example URL: /book/3
    """
    book = next((book for book in books_db if book["id"] == book_id), None)
    if book:
        return render_template('book_detail.html', book=book)
    return "Book not found!", 404

@app.route('/search')
def search():
    """
    Handles URL query parameters for searching.
    Searches for books by title or filters by genre.
    Example URL: /search?query=The&genre=Classic
    """
    query = request.args.get('query', '').lower()
    genre = request.args.get('genre', '').lower()
    
    results = books_db
    
    if query:
        results = [book for book in results if query in book['title'].lower()]
        
    if genre:
        results = [book for book in results if genre == book['genre'].lower()]
        
    return render_template('search_results.html', results=results, query=query, genre=genre)

@app.route('/add', methods=['GET', 'POST'])
def add_book():
    """
    BONUS FEATURE: Handles form submissions (both GET and POST).
    GET: Displays a form to add a new book.
    POST: Processes the form data and adds the book.
    """
    if request.method == 'POST':
        # Get data from the form
        title = request.form.get('title')
        author = request.form.get('author')
        genre = request.form.get('genre')
        
        # Basic validation
        if title and author and genre:
            new_id = max(book['id'] for book in books_db) + 1
            new_book = {
                "id": new_id,
                "title": title,
                "author": author,
                "genre": genre
            }
            books_db.append(new_book)
            return redirect(url_for('home')) # Redirect to the homepage after adding

    # If it's a GET request, just show the form
    return render_template('add_book.html')


if __name__ == '__main__':
    # The debug=True flag allows you to see errors in the browser and automatically reloads the server when you make changes.
    app.run(debug=True)

