#!/usr/bin/env python3
import os
import sys

def generate_code_snapshot(project_path):
    # Название выходного файла
    output_file = "project_snapshot.txt"
    
    # Список игнорируемых папок (стандарт для .NET)
    ignored_dirs = {
        'bin', 'obj', '.vs', '.git', 'packages', 
        '.idea', '.vscode', 'node_modules'
    }
    
    # Проверяем существование пути
    if not os.path.exists(project_path):
        print(f"Ошибка: Путь '{project_path}' не найден.")
        return

    project_path = os.path.abspath(project_path)
    files_processed = 0

    with open(output_file, 'w', encoding='utf-8') as out:
        for root, dirs, files in os.walk(project_path):
            # Фильтруем папки (модификация списка dirs на месте)
            dirs[:] = [d for d in dirs if d.lower() not in ignored_dirs]
            
            for file in files:
                if file.endswith('.cs'):
                    full_path = os.path.join(root, file)
                    rel_path = os.path.relpath(full_path, project_path)
                    
                    try:
                        with open(full_path, 'r', encoding='utf-8') as f:
                            content = f.read()
                        
                        # XML-подобная структура лучше воспринимается QWEN и другими LLM
                        out.write(f"<file path=\"{rel_path}\">\n")
                        out.write("<code>\n")
                        out.write(content)
                        out.write("\n</code>\n")
                        out.write("</file>\n\n")
                        
                        files_processed += 1
                        print(f"Добавлен: {rel_path}")
                    except Exception as e:
                        print(f"Ошибка при чтении {rel_path}: {e}")

    print(f"\nГотово! Обработано файлов: {files_processed}")
    print(f"Результат сохранен в: {os.path.join(os.getcwd(), output_file)}")

if __name__ == "__main__":
    # Если аргумент передан — используем его, иначе текущую папку
    target_path = sys.argv[1] if len(sys.argv) > 1 else "."
    generate_code_snapshot(target_path)
