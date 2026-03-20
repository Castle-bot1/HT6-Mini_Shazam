from src.database import SongDatabase
from src.recognize import record_and_recognize


# Index songs
db = SongDatabase()
db.index_directory("songs/")

while True:
    input("press enter to record and recognize a song...")
    best_name, best_score, all_scores = record_and_recognize(db)

    print(f"Match: {best_name} (score: {best_score})")
    print(f"Hash table stats: {db.table.stats()}")