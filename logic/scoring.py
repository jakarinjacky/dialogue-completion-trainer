def calculate(correct,time):
    if correct:
        return 10+max(0,5-time),5
    return -5,0
def badge(acc,time):
    if acc > 90:
        return "Accuracy Master"
    if time < 5:
        return "Fast Solver"
    return "Beginner Thinker"
import sqlite3
DB="database.db"

def save_progress(username, score, acc, avg_time):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("""
      UPDATE users
      SET score = score + ?,
          accuracy = ?,
          avg_time = ?,
          best_score = MAX(COALESCE(best_score,0), ?)
      WHERE username = ?
    """, (score, acc, avg_time, score, username))

    cur.execute("INSERT INTO stats(username, accuracy, avg_time) VALUES(?,?,?)",
                (username, acc, avg_time))
    conn.commit()
    conn.close()

def get_leaderboard(limit=10):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("""
      SELECT username, best_score
      FROM users
      ORDER BY best_score DESC
      LIMIT ?
    """, (limit,))
    rows = cur.fetchall()
    conn.close()
    return rows

def get_stats(username):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("""
      SELECT accuracy, avg_time
      FROM stats
      WHERE username=?
      ORDER BY played_at ASC
    """, (username,))
    rows = cur.fetchall()
    conn.close()
    return rows
