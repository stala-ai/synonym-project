
import sqlite3
from nltk.corpus import wordnet as wn

conn = sqlite3.connect("synonyms.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS synonyms (
    word TEXT NOT NULL,
    synonym TEXT NOT NULL,
    PRIMARY KEY (word, synonym)
)
""")

for synset in wn.all_synsets():
    words = set()

    for lemma in synset.lemmas():
        word = lemma.name().lower()

        # Keep single English words only
        if word.isalpha():
            words.add(word)

    for word in words:
        for synonym in words:
            if word != synonym:
                cursor.execute(
                    "INSERT OR IGNORE INTO synonyms VALUES (?, ?)",
                    (word, synonym)
                )

conn.commit()

cursor.execute("CREATE INDEX IF NOT EXISTS idx_word ON synonyms(word)")

cursor.execute("SELECT COUNT(*) FROM synonyms")
print("Synonym relationships:", cursor.fetchone()[0])

cursor.execute("SELECT COUNT(DISTINCT word) FROM synonyms")
print("Words with synonyms:", cursor.fetchone()[0])

conn.close()

print("Database created successfully!")
