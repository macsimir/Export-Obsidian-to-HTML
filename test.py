from pathlib import Path
import html

def filing_HTML_file(FILE_MD):
    # Преобразуем путь в объект Path
    md_path = Path(FILE_MD)
    
    # Создаем директорию Output, если она не существует
    output_dir = Path("Output")
    output_dir.mkdir(exist_ok=True)
    
    # Извлекаем только имя файла (без расширения .md) и добавляем .html
    html_filename = md_path.stem + ".html"
    html_file_path = output_dir / html_filename
    
    # Открываем MD файл для чтения
    with open(md_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    # Открываем HTML файл для записи
    with open(html_file_path, "w+", encoding="utf-8") as HTML_FILE:
        HTML_FILE.write(f'''
    <!DOCTYPE html>
    <html lang="en">
    <head>
    <meta charset="UTF-8">
    <link rel="stylesheet" href="../style.css">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{md_path.stem}</title>
    </head>
    <body>
    ''')
        
        in_code_block = False  # Флаг для отслеживания нахождения внутри блока кода
        
        for i, line in enumerate(lines, 1):
            # Убираем символ новой строки в конце
            visible = line.rstrip('\n')
            
            # Обработка начала/конца блока кода
            if line.startswith("```"):
                if not in_code_block:
                    # Начало блока кода
                    HTML_FILE.write("<pre><code>\n")
                    in_code_block = True
                else:
                    # Конец блока кода
                    HTML_FILE.write("</code></pre>\n")
                    in_code_block = False
                continue  # Пропускаем строку с ```
            
            # Если мы внутри блока кода
            if in_code_block:
                HTML_FILE.write(f"{html.escape(visible)}\n")  # Экранируем HTML-символы
                continue
            
            # Обработка заголовков (учитываем возможные пробелы после #)
            stripped_line = line.lstrip('#')
            hash_count = len(line) - len(stripped_line)
            
            # Определяем уровень заголовка по количеству #
            if hash_count == 6 and line.startswith("######"):
                HTML_FILE.write(f"<h6>{stripped_line.strip()}</h6>\n")
            elif hash_count == 5 and line.startswith("#####"):
                HTML_FILE.write(f"<h5>{stripped_line.strip()}</h5>\n")
            elif hash_count == 4 and line.startswith("####"):
                HTML_FILE.write(f"<h4>{stripped_line.strip()}</h4>\n")
            elif hash_count == 3 and line.startswith("###"):
                HTML_FILE.write(f"<h3>{stripped_line.strip()}</h3>\n")
            elif hash_count == 2 and line.startswith("##"):
                HTML_FILE.write(f"<h2>{stripped_line.strip()}</h2>\n")
            elif hash_count == 1 and line.startswith("#"):
                HTML_FILE.write(f"<h1>{stripped_line.strip()}</h1>\n")
            elif line.strip() == '':
                HTML_FILE.write("<br>\n")
            else:
                HTML_FILE.write(f"<p>{visible}</p>\n")  # Добавил тег <p> для обычного текста
        
        HTML_FILE.write('''
</body>
</html>
        ''')
    
    print(f"HTML файл успешно создан: {html_file_path}")
def get_all_files(path):
    path_obj = Path(path)
    
    # Рекурсивно получаем все файлы
    all_files = [str(file) for file in path_obj.rglob('*') if file.is_file()]
    for path_ in all_files:
        filing_HTML_file(path_)
    return all_files
get_all_files(path="/home/darkness/export/Base")
# Вызов функции с полным путем
# filing_HTML_file(FILE_MD = '/home/darkness/export/Base/Knowledge-Base/Backend/Python/1.Основы/Типы данных/3. Списки(list).md')