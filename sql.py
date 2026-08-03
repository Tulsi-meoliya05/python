# import sqlite3

# conn = sqlite3.connect("sqlite.db")

# conn.execute("""
#     CREATE TABLE student (
#         st_id INT AUTO_INCREMENT PRIMARY KEY,
#         st_name VARCHAR(50),
#         st_class VARCHAR(10),
#         st_email VARCHAR(30)
#     )
# """)

# conn.close()

# print("Table created successfully.") 



import sqlite3

conn = sqlite3.connect("sqlite.db")

ins = """
INSERT INTO student (st_name, st_class, st_email) VALUES
('Sid', 'MCA-2', 'sid@gmail.com'),
('Neha', 'IT-4', 'neha@gmail.com'),
('Mahesh', 'MCA-1', 'mahesh@gmail.com')
"""

conn.execute(ins)
conn.commit()
conn.close()

print("Data has been successfully inserted")