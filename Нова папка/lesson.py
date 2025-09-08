import sqlite3

# 1. Підключення до бази даних (або її створення, якщо вона не існує)
try:
    conn = sqlite3.connect('user_messages.db')
    cursor = conn.cursor()
    print("Підключення до бази даних успішне!")

    # 2. SQL-запит для створення таблиці
    create_table_sql = """
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        phone_number TEXT,
        subject TEXT,
        message_text TEXT NOT NULL
    );
    """
    cursor.execute(create_table_sql)
    print("Таблиця 'messages' успішно створена або вже існує.")

    # 3. SQL-запит для додавання записів
    insert_records_sql = """
    INSERT INTO messages (name, email, phone_number, subject, message_text) VALUES
    (?, ?, ?, ?, ?);
    """

    # 4. Дані для додавання
    messages_data = [
        ('Іван Петров', 'ivan.petrov@example.com', '123-456-7890', 'Питання щодо продукту', 'Доброго дня, мене цікавить інформація про ваш продукт.'),
        ('Марія Коваленко', 'maria.kovalenko@example.com', None, 'Співпраця', 'Хотіла б обговорити можливості співпраці.'),
        ('Олег Сидоренко', 'oleg.sydorenko@example.com', '987-654-3210', 'Звіт про помилку', 'Виявив помилку на вашому сайті, яка виникає при...'),
        ('Катерина Ткаченко', 'k.tkachenko@example.com', None, 'Відгук', 'Дуже задоволена вашим сервісом! Дякую!')
    ]

    # 5. Виконання запиту з даними (за допомогою параметризованого запиту)
    cursor.executemany(insert_records_sql, messages_data)
    conn.commit()
    print(f"{len(messages_data)} записів успішно додано до таблиці.")

    # 6. Перевірка результату (необов'язково, але корисно)
    print("\nДані в таблиці 'messages':")
    for row in cursor.execute("SELECT * FROM messages"):
        print(row)

except sqlite3.Error as e:
    print(f"Помилка SQLite: {e}")

finally:
    # 7. Закриття з'єднання
    if conn:
        conn.close()
        print("\nЗ'єднання з базою даних закрито.")