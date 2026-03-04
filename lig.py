import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
import re
import random
from datetime import datetime

# ================== НАСТРОЙКА ТЕМЫ ==================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class CyberShieldApp:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("🛡️ КиберЩит - Цифровая безопасность")
        self.root.geometry("1100x700")
        
        # Цвета
        self.colors = {
            "bg_dark": "#0B0E14",
            "bg_card": "#1A1E2A",
            "accent": "#2ECC71",
            "accent_dark": "#27AE60",
            "text": "#FFFFFF",
            "text_secondary": "#8A8F99",
            "danger": "#E74C3C",
            "danger_light": "#FF6B5B",
            "warning": "#F39C12"
        }
        
        # Чек-лист 
        self.checklist_items = [
            {"text": "🔐 Сложные пароли для всех сервисов", "done": False},
            {"text": "📱 Включена двухфакторная аутентификация", "done": False},
            {"text": "💾 Резервное копирование данных", "done": False},
            {"text": "🔄 Регулярное обновление программ", "done": False},
            {"text": "🔗 Не перехожу по ссылкам из сообщений", "done": False}
        ]
        
        # Вопросы для теста (4 вопроса)
        self.quiz_questions = [
            {
                "question": "Какая минимальная длина пароля?",
                "options": ["6", "8", "12", "15"],
                "correct": 2,
                "explanation": "Рекомендуется минимум 12 символов"
            },
            {
                "question": "Что такое 2FA?",
                "options": [
                    "Два пароля",
                    "Вход по SMS после пароля",
                    "Смена пароля",
                    "Пароль из двух слов"
                ],
                "correct": 1,
                "explanation": "Второй фактор защиты после пароля"
            },
            {
                "question": "Как распознать фишинг?",
                "options": [
                    "Официальный адрес",
                    "Угрозы и просьбы перейти по ссылке",
                    "Нет ошибок",
                    "От знакомого"
                ],
                "correct": 1,
                "explanation": "Фишинг играет на эмоциях и срочности"
            },
            {
                "question": "Что делать при звонке из 'банка'?",
                "options": [
                    "Назвать код",
                    "Перезвонить в банк",
                    "Перевести деньги",
                    "Сообщить данные карты"
                ],
                "correct": 1,
                "explanation": "Положите трубку и перезвоните сами"
            }
        ]
        
        self.quiz_score = 0
        self.quiz_current = 0
        
        # Создание интерфейса
        self.setup_ui()
        self.root.mainloop()
    
    def setup_ui(self):
        """Создание интерфейса"""
        
        # Верхняя панель
        header = ctk.CTkFrame(self.root, height=70, corner_radius=0, fg_color="#1A1E2A")
        header.pack(fill="x")
        
        ctk.CTkLabel(
            header, 
            text="🛡️ КИБЕРЩИТ", 
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color=self.colors["accent"]
        ).pack(side="left", padx=30, pady=15)
        
        # Основной контейнер
        main = ctk.CTkFrame(self.root, fg_color="#0B0E14")
        main.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Навигация
        nav = ctk.CTkFrame(main, width=200, corner_radius=15, fg_color="#1A1E2A")
        nav.pack(side="left", fill="y", padx=(0, 10))
        nav.pack_propagate(False)
        
        # Аватар
        ctk.CTkLabel(nav, text="👤", font=ctk.CTkFont(size=40)).pack(pady=30)
        ctk.CTkLabel(nav, text="Пользователь", font=ctk.CTkFont(size=14, weight="bold")).pack()
        
        # Кнопки меню
        buttons = [
            ("🏠 Главная", self.show_main),
            ("🔐 Пароли", self.show_passwords),
            ("📋 Чек-лист", self.show_checklist),
            ("📝 Тест", self.show_quiz),
            ("🚨 SOS", self.show_emergency),
            ("⚙️ Настройки", self.show_settings)
        ]
        
        for text, cmd in buttons:
            btn = ctk.CTkButton(
                nav, 
                text=text, 
                command=cmd, 
                anchor="w", 
                height=40,
                fg_color="transparent", 
                hover_color="#2A2E3A",
                font=ctk.CTkFont(size=13)
            )
            btn.pack(pady=5, padx=10, fill="x")
        
        # Контент
        self.content = ctk.CTkFrame(main, fg_color="#1A1E2A", corner_radius=15)
        self.content.pack(side="right", fill="both", expand=True)
        
        self.show_main()
    
    def clear(self):
        """Очистка контента"""
        for w in self.content.winfo_children():
            w.destroy()
    
    # ================== ГЛАВНАЯ ==================
    
    def show_main(self):
        self.clear()
        
        # Приветствие
        ctk.CTkLabel(
            self.content,
            text="🛡️ Добро пожаловать!",
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color=self.colors["accent"]
        ).pack(pady=40)
        
        # Статистика
        stats = ctk.CTkFrame(self.content, fg_color="#0B0E14", corner_radius=15)
        stats.pack(pady=20, padx=40, fill="x")
        
        ctk.CTkLabel(stats, text="📊 Ваш прогресс", font=ctk.CTkFont(size=18, weight="bold")).pack(pady=10)
        
        completed = sum(i["done"] for i in self.checklist_items)
        total = len(self.checklist_items)
        
        ctk.CTkLabel(stats, text=f"Чек-лист: {completed}/{total}", font=ctk.CTkFont(size=14)).pack(pady=5)
        
        # Быстрые действия
        actions = ctk.CTkFrame(self.content, fg_color="transparent")
        actions.pack(pady=30)
        
        ctk.CTkLabel(actions, text="⚡ Быстрый старт", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)
        
        btns = ctk.CTkFrame(actions, fg_color="transparent")
        btns.pack()
        
        for text, cmd in [
            ("🔐 Проверить пароль", self.show_passwords),
            ("📋 Чек-лист", self.show_checklist),
            ("📝 Пройти тест", self.show_quiz)
        ]:
            ctk.CTkButton(btns, text=text, command=cmd, width=180, height=40, corner_radius=10).pack(side="left", padx=5)
    
    # ПРОВЕРКА ПАРОЛЕЙ
    
    def show_passwords(self):
        """Экран проверки паролей (полная версия как была)"""
        self.clear()
        
        # Заголовок
        title = ctk.CTkLabel(
            self.content,
            text="🔐 Проверка надёжности пароля",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color=self.colors["accent"]
        )
        title.pack(pady=30, padx=30, anchor="w")
        
        # Поле ввода
        input_frame = ctk.CTkFrame(self.content, fg_color="#0B0E14", corner_radius=15)
        input_frame.pack(pady=20, padx=30, fill="x")
        
        ctk.CTkLabel(
            input_frame,
            text="Введите пароль для проверки:",
            font=ctk.CTkFont(size=14, weight="bold")
        ).pack(pady=10, padx=20, anchor="w")
        
        self.password_entry = ctk.CTkEntry(
            input_frame,
            placeholder_text="Например: MyP@ssw0rd2024",
            height=45,
            show="•",
            corner_radius=10
        )
        self.password_entry.pack(pady=10, padx=20, fill="x")
        
        check_btn = ctk.CTkButton(
            input_frame,
            text="🔍 Проверить",
            command=self.check_password,
            height=45,
            corner_radius=10,
            fg_color=self.colors["accent"],
            hover_color=self.colors["accent_dark"],
            font=ctk.CTkFont(size=14, weight="bold")
        )
        check_btn.pack(pady=15, padx=20)
        
        self.password_result = ctk.CTkFrame(self.content, fg_color="transparent")
        self.password_result.pack(pady=20, padx=30, fill="both", expand=True)
        
        # Советы
        tips_frame = ctk.CTkFrame(self.content, fg_color="#0B0E14", corner_radius=15)
        tips_frame.pack(pady=20, padx=30, fill="x")
        
        ctk.CTkLabel(
            tips_frame,
            text="💡 Советы по созданию надёжного пароля:",
            font=ctk.CTkFont(size=14, weight="bold")
        ).pack(pady=10, padx=20, anchor="w")
        
        tips = [
            "• Минимум 12 символов",
            "• Используйте заглавные И строчные буквы",
            "• Добавляйте цифры и спецсимволы (!@#$%)",
            "• Не используйте личные данные",
            "• Разные пароли для разных сервисов"
        ]
        
        for tip in tips:
            ctk.CTkLabel(
                tips_frame,
                text=tip,
                font=ctk.CTkFont(size=12),
                text_color=self.colors["text_secondary"],
                anchor="w"
            ).pack(pady=2, padx=40, anchor="w")
    
    def check_password(self):
        """Проверка пароля (полная версия)"""
        password = self.password_entry.get()
        
        if not password:
            messagebox.showwarning("Предупреждение", "Введите пароль!")
            return
        
        # Проверка критериев
        length = len(password) >= 12
        upper = any(c.isupper() for c in password)
        lower = any(c.islower() for c in password)
        digit = any(c.isdigit() for c in password)
        special = any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password)
        
        # Подсчет баллов
        criteria = [length, upper and lower, digit, special]
        score = sum(criteria)
        
        # Очистка результата
        for widget in self.password_result.winfo_children():
            widget.destroy()
        
        # Определение уровня
        if score >= 4 and length:
            level = "🚀 ВЫСОКИЙ"
            color = self.colors["accent"]
            emoji = "🏆"
            desc = "Отличный пароль! Так держать!"
        elif score >= 3:
            level = "⚠️ СРЕДНИЙ"
            color = self.colors["warning"]
            emoji = "🔨"
            desc = "Хорошо, но можно улучшить"
        elif score >= 2:
            level = "⚡ НИЗКИЙ"
            color = self.colors["warning"]
            emoji = "⚠️"
            desc = "Пароль требует доработки"
        else:
            level = "🔴 КРИТИЧЕСКИЙ"
            color = self.colors["danger"]
            emoji = "❌"
            desc = "Очень слабый пароль! Такой взламывается за секунды."
        
        result_frame = ctk.CTkFrame(self.password_result, fg_color="#0B0E14", corner_radius=15)
        result_frame.pack(fill="x")
        
        ctk.CTkLabel(
            result_frame,
            text=f"{emoji} Уровень: {level}",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=color
        ).pack(pady=15)
        
        progress = ctk.CTkProgressBar(result_frame, width=400, height=15, progress_color=color)
        progress.pack(pady=10)
        progress.set(score / 4)
        
        details_frame = ctk.CTkFrame(result_frame, fg_color="transparent")
        details_frame.pack(pady=15)
        
        checks = [
            f"Длина: {'✅' if length else '❌'} {len(password)}/12",
            f"Заглавные: {'✅' if upper else '❌'}",
            f"Строчные: {'✅' if lower else '❌'}",
            f"Цифры: {'✅' if digit else '❌'}",
            f"Спецсимволы: {'✅' if special else '❌'}"
        ]
        
        for i, check in enumerate(checks):
            ctk.CTkLabel(
                details_frame,
                text=check,
                font=ctk.CTkFont(size=12)
            ).grid(row=i//2, column=i%2, padx=10, pady=2, sticky="w")
        
        ctk.CTkLabel(
            result_frame,
            text=desc,
            font=ctk.CTkFont(size=12),
            text_color=color,
            wraplength=500
        ).pack(pady=15)
    
    #ЧЕК-ЛИСТ 
    
    def show_checklist(self):
        self.clear()
        
        ctk.CTkLabel(
            self.content,
            text="📋 Чек-лист",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=self.colors["accent"]
        ).pack(pady=30)
        
        # Прогресс
        completed = sum(i["done"] for i in self.checklist_items)
        total = len(self.checklist_items)
        
        prog = ctk.CTkFrame(self.content, fg_color="#0B0E14", corner_radius=10)
        prog.pack(pady=10, padx=40, fill="x")
        
        ctk.CTkLabel(prog, text=f"Прогресс: {completed}/{total}").pack(pady=10)
        
        # Список
        self.check_vars = []
        for i, item in enumerate(self.checklist_items):
            var = tk.BooleanVar(value=item["done"])
            self.check_vars.append(var)
            
            cb = ctk.CTkCheckBox(
                self.content,
                text=item["text"],
                variable=var,
                command=lambda idx=i: self.toggle_check(idx)
            )
            cb.pack(pady=5, padx=40, anchor="w")
        
        # Кнопка сброса
        ctk.CTkButton(
            self.content,
            text="Сбросить",
            command=self.reset_checklist,
            width=150,
            fg_color="transparent",
            border_width=2,
            border_color=self.colors["accent"]
        ).pack(pady=20)
    
    def toggle_check(self, idx):
        self.checklist_items[idx]["done"] = self.check_vars[idx].get()
        self.show_checklist()
    
    def reset_checklist(self):
        for i in range(len(self.checklist_items)):
            self.checklist_items[i]["done"] = False
        self.show_checklist()
    
    # ТЕСТ 
    
    def show_quiz(self):
        self.clear()
        self.quiz_current = 0
        self.quiz_score = 0
        self.show_question()
    
    def show_question(self):
        self.clear()
        
        if self.quiz_current >= len(self.quiz_questions):
            self.show_result()
            return
        
        q = self.quiz_questions[self.quiz_current]
        
        ctk.CTkLabel(
            self.content,
            text=f"Вопрос {self.quiz_current + 1}/{len(self.quiz_questions)}",
            font=ctk.CTkFont(size=16)
        ).pack(pady=20)
        
        ctk.CTkLabel(
            self.content,
            text=q["question"],
            font=ctk.CTkFont(size=18, weight="bold"),
            wraplength=500
        ).pack(pady=20)
        
        for i, opt in enumerate(q["options"]):
            btn = ctk.CTkButton(
                self.content,
                text=opt,
                command=lambda idx=i: self.check_answer(idx),
                height=40,
                width=300
            )
            btn.pack(pady=5)
    
    def check_answer(self, selected):
        q = self.quiz_questions[self.quiz_current]
        if selected == q["correct"]:
            self.quiz_score += 1
            result = "✅ Правильно!"
            color = self.colors["accent"]
        else:
            result = "❌ Неправильно"
            color = self.colors["danger"]
        
        self.clear()
        
        ctk.CTkLabel(self.content, text=result, font=ctk.CTkFont(size=24), text_color=color).pack(pady=30)
        ctk.CTkLabel(self.content, text=f"Правильный ответ: {q['options'][q['correct']]}").pack(pady=10)
        ctk.CTkLabel(self.content, text=q["explanation"], wraplength=500).pack(pady=10)
        
        ctk.CTkButton(
            self.content,
            text="Далее",
            command=self.next_question,
            width=200
        ).pack(pady=20)
    
    def next_question(self):
        self.quiz_current += 1
        self.show_question()
    
    def show_result(self):
        self.clear()
        
        percent = (self.quiz_score / len(self.quiz_questions)) * 100
        
        ctk.CTkLabel(
            self.content,
            text="📊 Результат",
            font=ctk.CTkFont(size=24, weight="bold")
        ).pack(pady=30)
        
        ctk.CTkLabel(
            self.content,
            text=f"{self.quiz_score}/{len(self.quiz_questions)}",
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color=self.colors["accent"]
        ).pack(pady=20)
        
        ctk.CTkLabel(self.content, text=f"{percent}% правильных ответов").pack(pady=10)
        
        ctk.CTkButton(
            self.content,
            text="Пройти заново",
            command=self.show_quiz,
            width=200
        ).pack(pady=20)
    
    #  ЭКСТРЕННЫЕ СИТУАЦИИ 
    
    def show_emergency(self):
        """Экстренные ситуации (полная версия как была)"""
        self.clear()
        
        # Заголовок
        title = ctk.CTkLabel(
            self.content,
            text="🚨 Экстренные ситуации",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color=self.colors["danger"]
        )
        title.pack(pady=30, padx=30, anchor="w")
        
        # Описание
        subtitle = ctk.CTkLabel(
            self.content,
            text="Выберите ситуацию для получения инструкции:",
            font=ctk.CTkFont(size=14),
            text_color=self.colors["text_secondary"]
        )
        subtitle.pack(pady=10, padx=30, anchor="w")
        
        # Контейнер кнопок
        situations_frame = ctk.CTkFrame(self.content, fg_color="transparent")
        situations_frame.pack(pady=20, padx=30, fill="both", expand=True)
        
        situations = [
            ("💳 Украли деньги с карты", self.show_emergency_money, self.colors["danger"]),
            ("🔓 Взломали аккаунт", self.show_emergency_hack, self.colors["warning"]),
            ("📞 Назвал код мошенникам", self.show_emergency_code, self.colors["danger"]),
            ("💻 Вирус на компьютере", self.show_emergency_virus, self.colors["warning"]),
            ("🎣 Попался на фишинг", self.show_emergency_phishing, self.colors["warning"])
        ]
        
        for text, cmd, color in situations:
            btn = ctk.CTkButton(
                situations_frame,
                text=text,
                command=cmd,
                height=60,
                corner_radius=10,
                fg_color="#0B0E14",
                hover_color=color,
                text_color=self.colors["text"],
                font=ctk.CTkFont(size=14, weight="bold"),
                anchor="w"
            )
            btn.pack(pady=5, fill="x")
    
    def show_emergency_money(self):
        self.show_emergency_detail(
            "💳 Украли деньги с карты",
            "🚨 НЕМЕДЛЕННО ЗАБЛОКИРУЙТЕ КАРТУ!\n\n"
            "📞 Телефоны банков:\n"
            "• Сбербанк: 900\n"
            "• Т-Банк: 8 (800) 333-33-33\n"
            "• Альфа-Банк: 8 (800) 200-00-00\n"
            "• ВТБ: 8 (800) 100-24-24\n\n"
            "2️⃣ Позвоните в банк по номеру на карте\n"
            "3️⃣ Напишите заявление в полицию\n\n"
            "✅ Чем быстрее заблокируете, тем выше шанс вернуть деньги!"
        )
    
    def show_emergency_hack(self):
        self.show_emergency_detail(
            "🔓 Взломали аккаунт",
            "1️⃣ Попробуйте восстановить доступ через «Забыли пароль?»\n"
            "2️⃣ Свяжитесь со службой поддержки сервиса\n"
            "3️⃣ Проверьте привязку телефона/почты\n"
            "4️⃣ Если взломали Госуслуги — проверьте кредиты!\n"
            "5️⃣ Включите двухфакторную аутентификацию"
        )
    
    def show_emergency_code(self):
        self.show_emergency_detail(
            "📞 Назвал код мошенникам",
            "🚨 НЕМЕДЛЕННО!\n\n"
            "1️⃣ ЗАБЛОКИРУЙТЕ КАРТУ (номера выше)\n"
            "2️⃣ Смените пароли на всех сервисах\n"
            "3️⃣ Включите двухфакторную аутентификацию\n\n"
            "⚠️ Сотрудники банка НИКОГДА не просят коды!"
        )
    
    def show_emergency_virus(self):
        self.show_emergency_detail(
            "💻 Вирус на компьютере",
            "1️⃣ Отключите интернет (Wi-Fi и кабель)\n"
            "2️⃣ Запустите полную проверку антивирусом\n"
            "3️⃣ Загрузитесь в безопасном режиме\n"
            "4️⃣ Сохраните важные файлы и переустановите систему\n"
            "5️⃣ После лечения смените все пароли с другого устройства"
        )
    
    def show_emergency_phishing(self):
        self.show_emergency_detail(
            "🎣 Попался на фишинг",
            "Если вы ввели данные на поддельном сайте:\n\n"
            "1️⃣ НЕМЕДЛЕННО СМЕНИТЕ ПАРОЛИ\n"
            "2️⃣ Если вводили данные карты — заблокируйте карту\n"
            "3️⃣ Включите двухфакторную аутентификацию\n"
            "4️⃣ Проверьте привязки в аккаунтах"
        )
    
    def show_emergency_detail(self, title, text):
        """Показать детальную инструкцию"""
        self.clear()
        
        ctk.CTkLabel(
            self.content,
            text=title,
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=self.colors["danger"]
        ).pack(pady=30, padx=30, anchor="w")
        
        text_frame = ctk.CTkFrame(self.content, fg_color="#0B0E14", corner_radius=15)
        text_frame.pack(pady=20, padx=30, fill="both", expand=True)
        
        ctk.CTkLabel(
            text_frame,
            text=text,
            font=ctk.CTkFont(size=14),
            justify="left",
            wraplength=600
        ).pack(pady=30, padx=30, anchor="w")
        
        ctk.CTkButton(
            self.content,
            text="🔙 Назад",
            command=self.show_emergency,
            height=40,
            corner_radius=10,
            fg_color=self.colors["accent"],
            hover_color=self.colors["accent_dark"],
            width=150
        ).pack(pady=20)
    
    # НАСТРОЙКИ 
    
    def show_settings(self):
        self.clear()
        
        ctk.CTkLabel(
            self.content,
            text="⚙️ Настройки",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=self.colors["accent"]
        ).pack(pady=30)
        
        # Тема
        theme_frame = ctk.CTkFrame(self.content, fg_color="#0B0E14", corner_radius=10)
        theme_frame.pack(pady=10, padx=40, fill="x")
        
        ctk.CTkLabel(theme_frame, text="Тема:", font=ctk.CTkFont(size=14, weight="bold")).pack(pady=10)
        
        def change_theme(choice):
            ctk.set_appearance_mode(choice)
        
        combo = ctk.CTkComboBox(
            theme_frame,
            values=["dark", "light", "system"],
            command=change_theme,
            width=150
        )
        combo.set("dark")
        combo.pack(pady=(0, 10))
        
        # О программе
        about = ctk.CTkFrame(self.content, fg_color="#0B0E14", corner_radius=10)
        about.pack(pady=10, padx=40, fill="x")
        
        ctk.CTkLabel(about, text="О программе", font=ctk.CTkFont(size=14, weight="bold")).pack(pady=10)
        ctk.CTkLabel(about, text="КиберЩит v2.0\nПроект по информационной безопасности\n2026").pack(pady=(0, 10))

# ЗАПУСК 

if __name__ == "__main__":
    try:
        app = CyberShieldApp()
    except Exception as e:
        print(f"Ошибка: {e}")
    finally:
        input("\nНажмите Enter для выхода...")