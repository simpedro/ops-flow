"""Standalone synthetic portfolio demonstration."""
import json
import sqlite3
from datetime import datetime, timezone

class Queue:
    def __init__(self, db=':memory:'):
        self.db = sqlite3.connect(db)
        self.db.execute('CREATE TABLE IF NOT EXISTS requests (id TEXT PRIMARY KEY, title TEXT NOT NULL, created TEXT NOT NULL, status TEXT NOT NULL, owner TEXT, finished TEXT)')
    def create(self, key, title):
        with self.db:
            return self.db.execute('INSERT OR IGNORE INTO requests VALUES (?, ?, ?, ?, NULL, NULL)', (key, title, now(), 'open')).rowcount == 1
    def claim(self, key, owner):
        if not owner.strip(): raise ValueError('Owner required')
        with self.db:
            return self.db.execute("UPDATE requests SET status='in_review', owner=? WHERE id=? AND status='open'", (owner,key)).rowcount == 1
    def finish(self, key, owner):
        with self.db:
            return self.db.execute("UPDATE requests SET status='closed', finished=? WHERE id=? AND status='in_review' AND owner=?", (now(),key,owner)).rowcount == 1
    def summary(self):
        return dict(self.db.execute('SELECT status, COUNT(*) FROM requests GROUP BY status'))

def now(): return datetime.now(timezone.utc).isoformat()

def demo():
    q=Queue(); q.create('DEMO-001','Review synthetic service alert'); q.claim('DEMO-001','analyst-demo'); q.finish('DEMO-001','analyst-demo'); return q.summary()

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
