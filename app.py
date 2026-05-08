import sqlite3
from flask import Flask, render_template, request, redirect, url_for, g

app = Flask(__name__)

# Path to the SQLite database file
DATABASE = 'flashcards.db'


# --- Database connection helpers ---

def get_db():
    """Open a database connection and store it on Flask's g object for this request."""
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row  # lets us access columns by name (row['question'])
    return g.db


@app.teardown_appcontext
def close_db(error):
    """Close the database connection at the end of every request."""
    db = g.pop('db', None)
    if db is not None:
        db.close()


def init_db():
    """Create the flashcards table if it doesn't already exist."""
    db = get_db()
    db.execute('''
        CREATE TABLE IF NOT EXISTS flashcards (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer   TEXT NOT NULL
        )
    ''')
    db.commit()


# --- Routes ---

@app.route('/')
def index():
    """Home page — shows links to the three main features."""
    return render_template('index.html')


@app.route('/create', methods=['GET', 'POST'])
def create():
    """
    GET  — show the blank create form.
    POST — save the new card to the database, then reload the form.
    """
    if request.method == 'POST':
        question = request.form['question'].strip()
        answer = request.form['answer'].strip()

        if question and answer:
            save_card(question, answer)

        return redirect(url_for('create'))

    return render_template('create.html')


def save_card(question, answer):
    """Insert a new flashcard row into the database."""
    db = get_db()
    db.execute(
        'INSERT INTO flashcards (question, answer) VALUES (?, ?)',
        [question, answer]
    )
    db.commit()


@app.route('/review')
def review():
    """
    Show one flashcard at a time.
    Uses ?id= in the URL to track which card is showing.
    Provides prev/next links so the user can step through all cards.
    """
    db = get_db()

    all_ids = get_all_ids(db)

    if not all_ids:
        return render_template('review.html', card=None)

    # Read the requested card id from the URL, default to the first card
    card_id = request.args.get('id', type=int, default=all_ids[0])

    # If the id isn't valid, fall back to the first card
    if card_id not in all_ids:
        card_id = all_ids[0]

    current_index = all_ids.index(card_id)
    card = fetch_card(db, card_id)

    prev_id = all_ids[current_index - 1] if current_index > 0 else None
    next_id = all_ids[current_index + 1] if current_index < len(all_ids) - 1 else None

    return render_template(
        'review.html',
        card=card,
        prev_id=prev_id,
        next_id=next_id,
        current=current_index + 1,
        total=len(all_ids)
    )


def get_all_ids(db):
    """Return a list of all flashcard IDs in insertion order."""
    rows = db.execute('SELECT id FROM flashcards ORDER BY id').fetchall()
    return [row['id'] for row in rows]


def fetch_card(db, card_id):
    """Fetch a single flashcard row by its id."""
    return db.execute('SELECT * FROM flashcards WHERE id = ?', [card_id]).fetchone()


@app.route('/browse')
def browse():
    """Show all flashcards in a scrollable list with both question and answer visible."""
    db = get_db()
    cards = db.execute('SELECT * FROM flashcards ORDER BY id').fetchall()
    return render_template('browse.html', cards=cards)


# --- App startup ---

if __name__ == '__main__':
    with app.app_context():
        init_db()
    app.run(debug=True, port=5001, host='0.0.0.0')
