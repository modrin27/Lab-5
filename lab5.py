import re
import csv

# =====================================================================
# ЗАДАНИЕ 1 / TASK 1
# Цель: Найти слова с заглавной буквы и слова перед двоеточием.
# Goal: Find capitalized words and words before a colon.
# =====================================================================

# Открываем текстовый файл и читаем его / Open the text file and read it
with open('task1-en.txt', 'r', encoding='utf-8') as file:
    text = file.read()

# 1. Слова с большой буквы / Words with a capital letter
# \b - граница слова, [A-Z] - заглавная, [a-z]* - строчные
# \b - word boundary, [A-Z] - uppercase, [a-z]* - lowercase
capital_words = re.findall(r'\b[A-Z][a-z]*\b', text)

# 2. Слова перед двоеточием / Words before a colon
# (?=\s*:) - просмотр вперед, ищем слово, после которого идет двоеточие
# (?=\s*:) - lookahead, find a word followed by a colon
colon_words = re.findall(r'\b\w+\b(?=\s*:)', text)

print("--- Задание 1 / Task 1 ---")
print("1. Words with a capital letter:", capital_words)
print("\n2. Words before a colon:", colon_words)


# =====================================================================
# ЗАДАНИЕ 2 / TASK 2
# Цель: Найти все закрывающие теги HTML без повторений.
# Goal: Find all closing HTML tags without repetitions.
# =====================================================================

with open('task2.html', 'r', encoding='utf-8') as file:
    html_text = file.read()

# Ищем все закрывающие теги и убираем дубликаты через set()
# Find all closing tags and remove duplicates using set()
closing_tags = set(re.findall(r'</\w+>', html_text))

print("\n--- Задание 2 / Task 2 ---")
print("Closing tags (Закрывающие теги):")
for tag in closing_tags:
    print(tag)


# =====================================================================
# ЗАДАНИЕ 3 / TASK 3
# Цель: Извлечь 5 полей (ID, Фамилия, Email, Дата, Сайт) и сохранить в CSV.
# Goal: Extract 5 fields (ID, Surname, Email, Date, Website) and save to CSV.
# =====================================================================

with open('task3.txt', 'r', encoding='utf-8') as file:
    messy_data = file.read()

print("\n--- Задание 3 / Task 3 ---")

# 1. Извлекаем ID (числа, не являющиеся частью даты) / Extract IDs (numbers not part of a date)
ids = re.findall(r'(?<![\w-])\d{1,4}(?![\w-])', messy_data)

# 2. Извлекаем фамилии (слова с большой буквы) / Extract surnames (words with a capital letter)
surnames = re.findall(r'\b[A-Z][a-z]+\b', messy_data)

# 3. Извлекаем Email / Extract Emails
emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', messy_data)

# 4. Извлекаем даты (ГГГГ-ММ-ДД) / Extract dates (YYYY-MM-DD)
dates = re.findall(r'\d{4}-\d{2}-\d{2}', messy_data)

# 5. Извлекаем сайты / Extract websites
websites = re.findall(r'https?://[^\s]+', messy_data)

# Объединяем списки в строки таблицы с помощью zip()
# Combine lists into table rows using zip()
combined_data = zip(ids, surnames, emails, dates, websites)

# Записываем данные в CSV файл / Write data to CSV file
with open('task3_result.csv', 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['ID', 'Surname', 'Email', 'Date', 'Website'])
    for row in combined_data:
        writer.writerow(row)

print("Data successfully saved to task3_result.csv")


# =====================================================================
# ДОПОЛНИТЕЛЬНОЕ ЗАДАНИЕ / ADDITIONAL TASK
# Цель: Найти 5 дат, 5 телефонов и 5 файлов в тексте с белым шумом.
# Goal: Find 5 dates, 5 phones, and 5 files in text with white noise.
# =====================================================================

with open('task_add.txt', 'r', encoding='utf-8') as file:
    noise_text = file.read()

# 1. Ищем даты / Find dates
dates_found = re.findall(r'\b\d{2,4}[-/\.]\d{1,2}[-/\.]\d{2,4}\b', noise_text)

# 2. Ищем номера телефонов / Find phone numbers
raw_phones = re.findall(r'\+?\d[\d\s\-\(\)]{8,}\d', noise_text)
# Фильтруем, чтобы не брать даты, похожие на телефоны / Filter out dates that look like phones
phones_found = [p for p in raw_phones if not re.match(r'^\d{4}-\d{2}-\d{2}$', p)]

# 3. Ищем названия файлов / Find filenames
raw_files = re.findall(r'[a-zA-Z0-9_\-\(\)]+\.[a-zA-Z0-9]+', noise_text)

filenames_found = []
for f in raw_files:
    # Пропускаем даты и их огрызки / Skip dates and date fragments
    if re.match(r'^\d{2,4}[-/\.]\d{1,2}[-/\.]\d{2,4}$', f) or re.match(r'^\d+\.\d+$', f):
        continue
    # Пропускаем IP-адреса / Skip IP addresses
    if re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$', f):
        continue
    # Оставляем только то, где есть буквы / Keep only strings with letters
    if re.search(r'[a-zA-Z]', f):
        filenames_found.append(f)

# Выводим результаты / Print results
print("\n--- Дополнительное задание / Additional Task ---")
print("1. Found dates (Найденные даты):")
for d in dates_found[:5]: print(" -", d)

print("\n2. Found phones (Найденные телефоны):")
for p in phones_found[:5]: print(" -", p)

print("\n3. Found filenames (Найденные файлы):")
for f in filenames_found[:5]: print(" -", f)