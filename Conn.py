import sqlite3

class Conn():
    def __init__(self):

        pass

    def get_db_connection(self, DB_path):
        conn = sqlite3.connect(DB_path)
        conn.row_factory = sqlite3.Row
        return conn

    def get_post(self, DB_path, ID):
        conn = self.get_db_connection(DB_path)
        Fraude = conn.execute('SELECT * FROM videos WHERE video_id = ?',
                            (ID,)).fetchone()
        conn.close()
        if Fraude is None:
            abort(404)
            print(Fraude)
        return Fraude