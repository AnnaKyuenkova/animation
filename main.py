#!/usr/bin/env python3
"""
Главный файл для запуска отдельных сцен
"""

import subprocess
import sys

SCENES = {
    "1": {"name": "SetupScene", "description": "Настройка компонентов"},
    "2": {"name": "NotepadTranslationScene", "description": "Преобразование Notepad"},
    "3": {"name": "MyAppTranslationScene", "description": "Преобразование MyApp"},
    "4": {"name": "ComparisonScene", "description": "Сравнение и преимущества"},
    "5": {"name": "FullScene", "description": "Полная сцена"}
}

def main():
    print("=" * 60)
    print("MANIM MEMORY ANIMATION - ВЫБОР СЦЕНЫ")
    print("=" * 60)
    
    for key, scene in SCENES.items():
        print(f"{key}. {scene['name']} - {scene['description']}")
    
    print("\n6. Запустить ВСЕ сцены последовательно")
    print("7. Быстрый тест (low quality)")
    print("=" * 60)
    
    choice = input("Выберите номер сцены: ").strip()
    
    if choice in SCENES:
        scene_name = SCENES[choice]["name"]
        file_name = f"scenes/{choice}_{scene_name.lower().replace('scene', '')}.py"
        run_scene(file_name, scene_name)
    
    elif choice == "6":
        run_all_scenes()
    
    elif choice == "7":
        scene_name = input("Введите имя сцены для быстрого теста: ").strip()
        run_quick_test(scene_name)
    
    else:
        print("Неверный выбор!")

def run_scene(file_path, scene_name, quality="-pql"):
    """Запускает конкретную сцену"""
    cmd = f"manim {quality} {file_path} {scene_name}"
    print(f"Запуск: {cmd}")
    subprocess.run(cmd, shell=True)

def run_all_scenes():
    """Запускает все сцены последовательно"""
    for key, scene in SCENES.items():
        if key != "5":  # Пропускаем полную сцену
            file_name = f"scenes/{key}_{scene['name'].lower().replace('scene', '')}.py"
            print(f"\nЗапуск сцены: {scene['name']}")
            run_scene(file_name, scene['name'])
            input("Нажмите Enter для продолжения...")

def run_quick_test(scene_name):
    """Быстрый тест в низком качестве"""
    # Ищем файл с этой сценой
    for key, scene in SCENES.items():
        if scene["name"].lower() == scene_name.lower():
            file_name = f"scenes/{key}_{scene['name'].lower().replace('scene', '')}.py"
            run_scene(file_name, scene['name'], "-pql")
            return
    print("Сцена не найдена!")

if __name__ == "__main__":
    main()