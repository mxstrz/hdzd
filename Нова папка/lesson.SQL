CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    phone_number TEXT,
    subject TEXT,
    message_text TEXT NOT NULL
);

INSERT INTO messages (name, email, phone_number, subject, message_text) VALUES
('Іван Петров', 'ivan.petrov@example.com', '123-456-7890', 'Питання щодо продукту', 'Доброго дня, мене цікавить інформація про ваш продукт...'),
('Марія Коваленко', 'maria.kovalenko@example.com', NULL, 'Співпраця', 'Хотіла б обговорити можливості співпраці...');