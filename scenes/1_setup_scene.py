from manim import *

class SetupScene(Scene):
    def construct(self):
        LARGE_FONT = 24
        MEDIUM_FONT = 20
        SMALL_FONT = 16
        
        title = Text("Преобразование виртуальных адресов в физические", font_size=LARGE_FONT, color=LIGHT_PINK)
        self.play(Write(title))
        self.wait(1)
        self.play(title.animate.to_edge(UP))
        
        # Создаем процессы
        notepad_process = self.create_process_table("Notepad.exe", BLUE, LARGE_FONT)
        myapp_process = self.create_process_table("MyApp.exe", GREEN, LARGE_FONT)
        physical_memory = self.create_physical_memory_table(LARGE_FONT)
        
        # Позиционируем ВЫШЕ - поднимаем все элементы
        notepad_process.shift(LEFT * 4 + UP * 1.5)
        myapp_process.shift(RIGHT * 4 + UP * 1.5)
        physical_memory.shift(UP * 1.5)
        
        # Анимация появления - ОДНОВРЕМЕННО оба процесса
        self.play(
            Create(notepad_process),
            Create(myapp_process),
            Create(physical_memory),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Показываем MMU
        mmu_notepad = self.create_mmu("MMU\nNotepad", BLUE, MEDIUM_FONT)
        mmu_myapp = self.create_mmu("MMU\nMyApp", GREEN, MEDIUM_FONT)
        
        mmu_notepad.next_to(notepad_process, DOWN, buff=0.3)
        mmu_myapp.next_to(myapp_process, DOWN, buff=0.3)
        
        self.play(Create(mmu_notepad), Create(mmu_myapp), run_time=1.5)
        self.wait(1)
        
        # Показываем Lookup Tables
        lookup_table_notepad = self.create_lookup_table("Lookup Table\nNotepad", BLUE, MEDIUM_FONT)
        lookup_table_myapp = self.create_lookup_table("Lookup Table\nMyApp", GREEN, MEDIUM_FONT)
        
        lookup_table_notepad.next_to(mmu_notepad, DOWN, buff=0.2)
        lookup_table_myapp.next_to(mmu_myapp, DOWN, buff=0.2)
        
        self.play(Create(lookup_table_notepad), Create(lookup_table_myapp), run_time=1.5)
        self.wait(2)
        
        # ДЕМОНСТРАЦИЯ ПРЕОБРАЗОВАНИЯ АДРЕСОВ (только для 7F793950000)
        self.show_single_address_translation(
            notepad_process, myapp_process, physical_memory,
            mmu_notepad, mmu_myapp,
            lookup_table_notepad, lookup_table_myapp,
            MEDIUM_FONT
        )
        
        self.wait(3)
    
    # Все остальные методы остаются без изменений...
    def show_single_address_translation(self, notepad_process, myapp_process, physical_memory,
                                      mmu_notepad, mmu_myapp, lookup_table_notepad, lookup_table_myapp,
                                      font_size):
        """Демонстрирует преобразование только для адреса 7F793950000"""
        
        explanation = Text("Преобразование адреса 0x7F7'93950000", font_size=font_size, color=LIGHT_PINK)
        explanation.to_edge(DOWN)
        self.play(Write(explanation))
        self.wait(1)
        
        # Индексы для адреса 7F793950000 (второй элемент в списках)
        virt_idx = 1  # 0x7F7'93950000
        notepad_phys_idx = 4  # BC650000
        myapp_phys_idx = 0    # 33CE0000
        
        # Подсвечиваем виртуальные адреса светло-розовым
        notepad_virt_cell = notepad_process[1][virt_idx]
        myapp_virt_cell = myapp_process[1][virt_idx]
        
        notepad_virt_highlight = notepad_virt_cell[0].copy()
        myapp_virt_highlight = myapp_virt_cell[0].copy()
        
        # Устанавливаем розовую заливку для виртуальных адресов
        notepad_virt_highlight.set_fill(LIGHT_PINK, opacity=0.5)
        notepad_virt_highlight.set_stroke(LIGHT_PINK, width=3)
        
        myapp_virt_highlight.set_fill(LIGHT_PINK, opacity=0.5)
        myapp_virt_highlight.set_stroke(LIGHT_PINK, width=3)
        
        # Подсвечиваем MMU и Lookup Table прямоугольниками
        mmu_notepad_highlight = SurroundingRectangle(mmu_notepad, color=LIGHT_PINK, stroke_width=3)
        mmu_myapp_highlight = SurroundingRectangle(mmu_myapp, color=LIGHT_PINK, stroke_width=3)
        
        lookup_notepad_highlight = SurroundingRectangle(lookup_table_notepad, color=LIGHT_PINK, stroke_width=3)
        lookup_myapp_highlight = SurroundingRectangle(lookup_table_myapp, color=LIGHT_PINK, stroke_width=3)
        
        # Подсвечиваем физические адреса цветами процессов
        notepad_phys_cell = physical_memory[1][notepad_phys_idx]
        myapp_phys_cell = physical_memory[1][myapp_phys_idx]
        
        notepad_phys_highlight = notepad_phys_cell[0].copy()
        myapp_phys_highlight = myapp_phys_cell[0].copy()
        
        # Светло-голубой для Notepad, светло-зеленый для MyApp
        notepad_phys_highlight.set_fill(BLUE, opacity=0.5)
        notepad_phys_highlight.set_stroke(BLUE, width=3)
        
        myapp_phys_highlight.set_fill(GREEN, opacity=0.5)
        myapp_phys_highlight.set_stroke(GREEN, width=3)
        
        # Создаем стрелки ОТ ГРАНИЦ ячеек (не заходят внутрь)
        
        # Стрелки от виртуальных адресов к MMU
        arrow1_notepad = Arrow(
            notepad_virt_cell.get_bottom() + DOWN * 0.1,
            mmu_notepad.get_top() + UP * 0.1,
            buff=0, color=LIGHT_PINK, stroke_width=3,
            max_tip_length_to_length_ratio=0.15
        )
        
        arrow1_myapp = Arrow(
            myapp_virt_cell.get_bottom() + DOWN * 0.1,
            mmu_myapp.get_top() + UP * 0.1,
            buff=0, color=LIGHT_PINK, stroke_width=3,
            max_tip_length_to_length_ratio=0.15
        )
        
        # Стрелки от MMU к Lookup Table
        arrow2_notepad = Arrow(
            mmu_notepad.get_bottom() + DOWN * 0.1,
            lookup_table_notepad.get_top() + UP * 0.1,
            buff=0, color=YELLOW, stroke_width=3,
            max_tip_length_to_length_ratio=0.15
        )
        
        arrow2_myapp = Arrow(
            mmu_myapp.get_bottom() + DOWN * 0.1,
            lookup_table_myapp.get_top() + UP * 0.1,
            buff=0, color=YELLOW, stroke_width=3,
            max_tip_length_to_length_ratio=0.15
        )
        
        # Стрелки от Lookup Table к НИЖНЕЙ ГРАНИЦЕ физических адресов
        arrow3_notepad = Arrow(
            lookup_table_notepad.get_bottom() + DOWN * 0.1,
            notepad_phys_cell.get_bottom() + DOWN * 0.1,
            buff=0, color=BLUE, stroke_width=3,
            max_tip_length_to_length_ratio=0.15
        )
        
        arrow3_myapp = Arrow(
            lookup_table_myapp.get_bottom() + DOWN * 0.1,
            myapp_phys_cell.get_bottom() + DOWN * 0.1,
            buff=0, color=GREEN, stroke_width=3,
            max_tip_length_to_length_ratio=0.15
        )
        
        # Метки преобразования
        notepad_label = Text("Notepad: 0x7F7'93950000 → 0xBC650000", 
                        font_size=font_size-2, color=BLUE)
        myapp_label = Text("MyApp: 0x7F7'93950000 → 0x33CE0000", 
                        font_size=font_size-2, color=GREEN)

        # Создаем группу и позиционируем над всеми элементами
        labels_group = VGroup(notepad_label, myapp_label)
        labels_group.arrange(RIGHT, buff=3)
        labels_group.to_edge(UP).shift(DOWN * 1.5)
        
        # АНИМАЦИЯ
        
        # 1. Подсвечиваем виртуальные адреса (одновременно)
        self.play(
            FadeIn(notepad_virt_highlight),
            FadeIn(myapp_virt_highlight),
            run_time=1
        )
        self.wait(1)
        
        # 2. Показываем стрелки к MMU и подсвечиваем MMU
        self.play(
            Create(arrow1_notepad),
            Create(arrow1_myapp),
            run_time=1
        )
        self.play(
            Create(mmu_notepad_highlight),
            Create(mmu_myapp_highlight),
            run_time=1
        )
        self.wait(1)
        
        # 3. Показываем стрелки к Lookup Table и подсвечиваем Lookup Table
        self.play(
            Create(arrow2_notepad),
            Create(arrow2_myapp),
            run_time=1
        )
        self.play(
            Create(lookup_notepad_highlight),
            Create(lookup_myapp_highlight),
            run_time=1
        )
        self.wait(1)
        
        # 4. Показываем стрелки к физической памяти и подсвечиваем физические адреса
        self.play(
            Create(arrow3_notepad),
            Create(arrow3_myapp),
            run_time=1
        )
        self.play(
            FadeIn(notepad_phys_highlight),
            FadeIn(myapp_phys_highlight),
            run_time=1
        )
        
        # 5. Показываем метки преобразования
        self.play(
            Write(notepad_label),
            Write(myapp_label),
            run_time=1
        )

        self.wait(2)

        # УБИРАЕМ ТОЛЬКО СТРЕЛКИ И ОБЪЯСНЕНИЕ
        arrows_and_explanation = [
            arrow1_notepad, arrow1_myapp,
            arrow2_notepad, arrow2_myapp,
            arrow3_notepad, arrow3_myapp,
            explanation
        ]

        self.play(*[FadeOut(element) for element in arrows_and_explanation], run_time=1)

        self.wait(0.5)        
        # Финальное объяснение - МЕЖДУ MMU ТАБЛИЦАМИ ПРОЦЕССОВ
        # Первая часть текста (светло-розовая)
        text_part1 = Text(
            "Изоляция процессов:\n" +
            "один виртуальный адрес → \n" +
            "→ разные физические адреса\n",
            font_size=font_size-3,
            color=LIGHT_PINK
        )

        # Вторая часть текста (другой цвет, например желтый)
        text_part2 = Text(
            "MMU + Lookup Table\n" +
            "обеспечивают безопасное\n" +
            "разделение памяти",
            font_size=font_size-3,
            color=YELLOW  # или любой другой цвет
        )
        final_text = VGroup(text_part1, text_part2).arrange(DOWN, buff=0.2)
        # Позиционируем МЕЖДУ MMU таблицами процессов (по горизонтали между ними)
        final_text.move_to([
            (mmu_notepad.get_center()[0] + mmu_myapp.get_center()[0]) / 2 + 1,
            mmu_notepad.get_center()[1],
            0
        ])        
        self.play(
            FadeOut(explanation),
            Write(final_text)
        )
        self.wait(3)
        
        # Убираем все оставшиеся элементы в конце
        remaining_elements = [
            notepad_virt_highlight, myapp_virt_highlight,
            mmu_notepad_highlight, mmu_myapp_highlight,
            lookup_notepad_highlight, lookup_myapp_highlight,
            notepad_phys_highlight, myapp_phys_highlight,
            notepad_label, myapp_label,
            final_text
        ]

        self.play(*[FadeOut(element) for element in remaining_elements], run_time=1)    

    # Остальные методы без изменений...
    def create_process_table(self, process_name, color, font_size):
        """Создает таблицу виртуальных адресов процесса"""
        main_group = VGroup()
        
        title = Text(process_name, font_size=font_size, color=color)
        main_group.add(title)
        
        grid = VGroup()
        rows = 5
        cell_height = 0.5
        cell_width = 3.2
        
        virtual_addresses = [
            "0x000'00000000",
            "0x7F7'93950000",
            "0x7F7'93951000", 
            "0x7F7'93952000",
            "0x7FF'FFFFFFFF"
        ]
        
        for i in range(rows):
            cell = Rectangle(
                height=cell_height, width=cell_width,
                stroke_color=color, stroke_width=2,
                fill_color=color, fill_opacity=0.0
            )
            
            address_text = Text(virtual_addresses[i], font_size=font_size-4)
            address_text.move_to(cell.get_center())
            
            cell_group = VGroup(cell, address_text)
            cell_group.move_to([0, -i * cell_height, 0])
            grid.add(cell_group)
        
        grid.next_to(title, DOWN, buff=0.2)
        main_group.add(grid)
        
        caption = Text("Виртуальные адреса", font_size=font_size-6, color=color)
        caption.next_to(grid, DOWN, buff=0.1)
        main_group.add(caption)
        
        return main_group
    
    def create_physical_memory_table(self, font_size):
        """Создает таблицу физических адресов"""
        main_group = VGroup()
        
        title = Text("Физическая память (RAM)", font_size=font_size, color=WHITE)
        main_group.add(title)
        
        grid = VGroup()
        rows = 5
        cell_height = 0.5
        cell_width = 2.5
        
        physical_addresses = [
            "0x33CE0000",
            "0x63A20000", 
            "0xAFDA0000",
            "0xB2BA5000",
            "0xBC650000"
        ]
        
        for i in range(rows):
            cell = Rectangle(
                height=cell_height, width=cell_width,
                stroke_color=WHITE, stroke_width=2,
                fill_color=WHITE, fill_opacity=0.0
            )
            
            address_text = Text(physical_addresses[i], font_size=font_size-4)
            address_text.move_to(cell.get_center())
            
            cell_group = VGroup(cell, address_text)
            cell_group.move_to([0, -i * cell_height, 0])
            grid.add(cell_group)
        
        grid.next_to(title, DOWN, buff=0.2)
        main_group.add(grid)
        
        return main_group
    
    def create_mmu(self, name, color, font_size):
        """Создает блок MMU"""
        mmu_rect = RoundedRectangle(
            height=0.8, width=1.8, corner_radius=0.2,
            stroke_color=color, stroke_width=3,
            fill_color=color, fill_opacity=0.2
        )
        
        title = Text(name, font_size=font_size-4, color=color)
        title.move_to(mmu_rect.get_center())
        
        return VGroup(mmu_rect, title)
    
    def create_lookup_table(self, name, color, font_size):
        """Создает Lookup Table"""
        table_rect = Rectangle(
            height=0.7, width=1.8,
            stroke_color=color, stroke_width=2,
            fill_color=color, fill_opacity=0.1
        )
        
        title = Text(name, font_size=font_size-6, color=color)
        title.move_to(table_rect.get_center())
        
        return VGroup(table_rect, title)