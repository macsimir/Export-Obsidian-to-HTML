from pathlib import Path

def get_all_files_pathlib(path):
    """Получить все файлы с использованием pathlib"""
    path_obj = Path(path)
    
    # Рекурсивно получаем все файлы
    all_files = [str(file) for file in path_obj.rglob('*') if file.is_file()]
    
    return all_files

# Использование
folder_path = "/home/darkness/export/Base"
all_files = get_all_files_pathlib(folder_path)

for file in all_files:
    print(file)