import sqlite3
import csv


conn = sqlite3.connect('employee.db')


cursor = conn.cursor()
print('database conneted')


cursor.execute('''
    CREATE TABLE IF NOT EXISTS Empdetail (
        empno INTEGER PRIMARY KEY,
        name TEXT NOT NULL, 
        city TEXT,
        designation TEXT,
        salary REAL,
        dateofjoin TEXT
    )
''')
print('table created')


employees = [
    (101, 'John Doe', 'New York', 'Manager', 80000, '2021-06-15'),
    (102, 'Jane Smith', 'Los Angeles', 'Engineer', 70000, '2020-08-10'),
    (103, 'Bob Johnson', 'Chicago', 'Analyst', 60000, '2019-07-25'),
    (104, 'Alice Brown', 'Houston', 'Developer', 65000, '2022-04-12'),
    (105, 'Michael Lee', 'Phoenix', 'Consultant', 72000, '2021-09-05'),
    (106, 'Susan Green', 'Philadelphia', 'Technician', 58000, '2023-02-20'),
    (107, 'David White', 'San Antonio', 'Administrator', 75000, '2020-11-11'),
    (108, 'Emma Black', 'Dallas', 'Support', 62000, '2022-12-01'),
    (109, 'Chris Red', 'San Diego', 'HR', 68000, '2023-05-19'),
    (110, 'Olivia Blue', 'San Francisco', 'Accountant', 73000, '2021-03-17')
]

cursor.executemany('''INSERT OR IGNORE INTO Empdetail (empno, name, city, designation, salary, dateofjoin)
                VALUES (?, ?, ?, ?, ?, ?)''', employees)

cursor.execute('SELECT * FROM Empdetail')
rows = cursor.fetchall()


print("Employee Table:")
for row in rows:
    print(row)


with open('employee.csv', 'w', newline='') as csvfile:
    csvwriter = csv.writer(csvfile)
   
    csvwriter.writerow(['empno', 'name', 'city', 'designation', 'salary', 'dateofjoin'])
   
    csvwriter.writerows(rows)

print("Employee data exported to 'employee_data.csv' successfully.")


conn.commit()
conn.close()
