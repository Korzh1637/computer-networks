import psycopg2


class Database:
    def __init__(self):
        self.params = {
            "dbname": "quotes_db",
            "user": "postgres",
            "password": "...",
            "host": "db-for-quotes",
            "port": "5432"
            }
        self.conn = None
        self.cursor = None
    
    def __enter__(self):
        self.conn = psycopg2.connect(**self.params)
        self.cursor = self.conn.cursor()
        self.create_table()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.cursor:
            self.cursor.close()
        if self.conn:
            if exc_type:
                self.conn.rollback()  # откат при ошибке
            else:
                self.conn.commit()  # commit при успехе
            self.conn.close()

    def create_table(self):
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS quotes
                            (id SERIAL PRIMARY KEY,
                            author TEXT,
                            text TEXT,
                            tags TEXT,
                            tags_count INTEGER)""")
        self.conn.commit()
    
    def save_quotes(self, quotes):
        for quote in quotes:
            self.cursor.execute("""INSERT INTO quotes
                (author, text, tags, tags_count)
                VALUES (%s, %s, %s, %s)""",
                (quote[0], quote[1], quote[2], quote[3]))
        self.conn.commit()
        return len(quotes)
    
    def get_all_quotes(self):
        self.cursor.execute("SELECT id, author, text, tags, tags_count FROM quotes")
        columns = [desc[0] for desc in self.cursor.description]
        rows = self.cursor.fetchall()
        
        result = []
        for row in rows:
            result.append(dict(zip(columns, row)))
        return result
    
    # def close(self):
    #     if self.cursor:
    #         self.cursor.close()
    #     if self.conn:
    #         self.conn.close()