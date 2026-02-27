import json
import os
from datetime import datetime

class PetCareRecord:
    def __init__(self, id, питомец, тип, корм, график, визиты, заметка):
        self.id = id
        self.питомец = питомец
        self.тип = тип
        self.корм = корм
        self.график = график
        self.визиты = визиты
        self.заметка = заметка
        self.дата_создания = datetime.now().strftime("%d.%m.%Y %H:%M")

    def to_dict(self):
        return {
            "id": self.id,
            "питомец": self.питомец,
            "тип": self.тип,
            "корм": self.корм,
            "график": self.график,
            "визиты": self.визиты,
            "заметка": self.заметка,
            "дата_создания": self.дата_создания
        }

    @staticmethod
    def from_dict(data):
        record = PetCareRecord(
            id=data["id"],
            питомец=data["питомец"],
            тип=data["тип"],
            корм=data["корм"],
            график=data["график"],
            визиты=data["визиты"],
            заметка=data["заметка"]
        )
        record.дата_создания = data.get("дата_создания", "Не указано")
        return record

    def __str__(self):
        return f"""
{'='*60}
🆔 ID: {self.id}
🐾 Питомец: {self.питомец}
📌 Тип: {self.тип}
🍖 Корм: {self.корм}
⏰ График: {self.график}
🏥 Визиты: {self.визиты}
📝 Заметка: {self.заметка}
📅 Создано: {self.дата_создания}
{'='*60}"""


class PetCareManager:
    def __init__(self, filename="pet_care_data.json"):
        self.filename = filename
        self.records = []
        self.next_id = 1
        self.load_data()

    def get_sample_data(self):
        return [
            {
                "id": 1,
                "питомец": "Барсик",
                "тип": "кот",
                "корм": "Whiskas сухой корм, влажный корм Royal Canin",
                "график": "Кормление 2 раза в день (8:00, 20:00)",
                "визиты": "Ветеринар 15.03.2026 - плановый осмотр",
                "заметка": "Любит играть с мячиком, не давать молоко",
                "дата_создания": "01.01.2026 10:00"
            },
            {
                "id": 2,
                "питомец": "Шарик",
                "тип": "собака",
                "корм": "Сухой корм Purina Pro Plan, мясо куриное",
                "график": "Кормление 3 раза в день (7:00, 14:00, 21:00), прогулки 2 раза",
                "визиты": "Прививка 20.03.2026, грумер 25.03.2026",
                "заметка": "Активный, любит долгие прогулки, боится пылесоса",
                "дата_создания": "02.01.2026 11:30"
            },
            {
                "id": 3,
                "питомец": "Кеша",
                "тип": "попугай",
                "корм": "Зерновая смесь Padovan, фрукты (яблоки, груши)",
                "график": "Кормление 2 раза в день (9:00, 18:00), вода меняется ежедневно",
                "визиты": "Ветеринар-орнитолог 10.04.2026",
                "заметка": "Разговаривает, любит музыку, клетку чистить раз в неделю",
                "дата_создания": "03.01.2026 14:15"
            },
            {
                "id": 4,
                "питомец": "Мурка",
                "тип": "кот",
                "корм": "Натуральная еда: курица, рыба, творог",
                "график": "Кормление 2 раза в день (8:00, 19:00)",
                "визиты": "Стерилизация 05.03.2026, следующий осмотр 05.09.2026",
                "заметка": "Осторожная с незнакомцами, любит спать на подоконнике",
                "дата_создания": "04.01.2026 09:45"
            },
            {
                "id": 5,
                "питомец": "Бобик",
                "тип": "собака",
                "корм": "Сухой корм Hills, консервы Pedigree",
                "график": "Кормление 2 раза в день (8:00, 20:00), прогулка вечером",
                "визиты": "Вакцинация 01.04.2026",
                "заметка": "Пожиратель обуви, дрессировка по командам",
                "дата_создания": "05.01.2026 16:20"
            },
            {
                "id": 6,
                "питомец": "Рекс",
                "тип": "хомяк",
                "корм": "Зерновая смесь, овощи (морковь, огурец), семечки",
                "график": "Кормление 1 раз вечером (19:00), вода каждый день",
                "визиты": "Нет запланированных",
                "заметка": "Ночной образ жизни, бегает в колесе, убирать клетку раз в неделю",
                "дата_создания": "06.01.2026 12:00"
            },
            {
                "id": 7,
                "питомец": "Тузик",
                "тип": "собака",
                "корм": "Натуралка: гречка с говядиной, овощи",
                "график": "Кормление 2 раза (7:30, 19:30), 3 прогулки в день",
                "визиты": "Чистка зубов у ветеринара 12.04.2026",
                "заметка": "Крупная порода, нужны активные прогулки, дружит с детьми",
                "дата_создания": "07.01.2026 08:30"
            }
        ]

    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.records = [PetCareRecord.from_dict(r) for r in data.get("pets", [])]
                    if self.records:
                        self.next_id = max(r.id for r in self.records) + 1
                    print(f"✅ Загружено {len(self.records)} записей из файла")
            except Exception as e:
                print(f"⚠️ Ошибка загрузки: {e}")
                print("📦 Загружаем тестовые данные...")
                self._load_sample_data()
        else:
            print("📦 Файл не найден. Загружаем тестовые данные...")
            self._load_sample_data()

    def _load_sample_data(self):
        sample = self.get_sample_data()
        self.records = [PetCareRecord.from_dict(r) for r in sample]
        self.next_id = 8
        self.save_data()
        print(f"✅ Загружено {len(self.records)} тестовых записей")

    def save_data(self):
        try:
            data = {"pets": [r.to_dict() for r in self.records]}
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print("✅ Данные сохранены")
            return True
        except Exception as e:
            print(f"❌ Ошибка сохранения: {e}")
            return False

    def add_record(self):
        print("\n➕ ДОБАВЛЕНИЕ НОВОЙ ЗАПИСИ")
        print("-" * 40)

        try:
            питомец = input("🐾 Имя питомца: ").strip()
            if not питомец:
                print("❌ Имя не может быть пустым!")
                return False

            тип = input("📌 Тип (кот/собака/попугай/хомяк/другое): ").strip().lower()
            if not тип:
                print("❌ Тип не может быть пустым!")
                return False

            корм = input("🍖 Корм: ").strip()
            if not корм:
                корм = "Не указано"

            график = input("⏰ График ухода: ").strip()
            if not график:
                график = "Не указано"

            визиты = input("🏥 Визиты к ветеринару: ").strip()
            if not визиты:
                визиты = "Нет запланированных"

            заметка = input("📝 Заметка: ").strip()
            if not заметка:
                заметка = "Нет заметок"

            record = PetCareRecord(
                id=self.next_id,
                питомец=питомец,
                тип=тип,
                корм=корм,
                график=график,
                визиты=визиты,
                заметка=заметка
            )

            self.records.append(record)
            self.next_id += 1
            self.save_data()

            print(f"\n✅ Запись добавлена! ID: {record.id}")
            return True

        except Exception as e:
            print(f"❌ Ошибка: {e}")
            return False

    def show_all(self):
        print("\n📋 ВСЕ ЗАПИСИ")
        print("=" * 60)

        if not self.records:
            print("📭 Нет записей")
            return

        for record in self.records:
            print(record)

        print(f"\n📊 Всего записей: {len(self.records)}")

    def show_by_id(self):
        try:
            id_str = input("\n🔍 Введите ID записи: ").strip()
            if not id_str:
                print("❌ ID не может быть пустым!")
                return

            record_id = int(id_str)
            record = self.find_by_id(record_id)

            if record:
                print(record)
            else:
                print(f"❌ Запись с ID {record_id} не найдена!")

        except ValueError:
            print("❌ Неверный формат ID (должно быть число)!")
        except Exception as e:
            print(f"❌ Ошибка: {e}")

    def find_by_id(self, record_id):
        for record in self.records:
            if record.id == record_id:
                return record
        return None

    def edit_record(self):
        print("\n✏️ РЕДАКТИРОВАНИЕ ЗАПИСИ")
        print("-" * 40)

        try:
            id_str = input("🔍 Введите ID записи для редактирования: ").strip()
            if not id_str:
                print("❌ ID не может быть пустым!")
                return

            record_id = int(id_str)
            record = self.find_by_id(record_id)

            if not record:
                print(f"❌ Запись с ID {record_id} не найдена!")
                return

            print(f"\nТекущие данные:")
            print(record)

            print("\n📝 Введите новые данные (оставьте пустым, чтобы не менять):")

            питомец = input(f"🐾 Имя питомца [{record.питомец}]: ").strip()
            if питомец:
                record.питомец = питомец

            тип = input(f"📌 Тип [{record.тип}]: ").strip().lower()
            if тип:
                record.тип = тип

            корм = input(f"🍖 Корм [{record.корм}]: ").strip()
            if корм:
                record.корм = корм

            график = input(f"⏰ График [{record.график}]: ").strip()
            if график:
                record.график = график

            визиты = input(f"🏥 Визиты [{record.визиты}]: ").strip()
            if визиты:
                record.визиты = визиты

            заметка = input(f"📝 Заметка [{record.заметка}]: ").strip()
            if заметка:
                record.заметка = заметка

            self.save_data()
            print("\n✅ Запись обновлена!")

        except ValueError:
            print("❌ Неверный формат ID!")
        except Exception as e:
            print(f"❌ Ошибка: {e}")

    def delete_record(self):
        print("\n🗑️ УДАЛЕНИЕ ЗАПИСИ")
        print("-" * 40)

        try:
            id_str = input("🔍 Введите ID записи для удаления: ").strip()
            if not id_str:
                print("❌ ID не может быть пустым!")
                return

            record_id = int(id_str)
            record = self.find_by_id(record_id)

            if not record:
                print(f"❌ Запись с ID {record_id} не найдена!")
                return

            confirm = input(f"⚠️ Вы уверены, что хотите удалить '{record.питомец}'? (да/нет): ").strip().lower()

            if confirm in ['да', 'yes', 'y']:
                self.records.remove(record)
                self.save_data()
                print(f"✅ Запись '{record.питомец}' удалена!")
            else:
                print("❌ Удаление отменено")

        except ValueError:
            print("❌ Неверный формат ID!")
        except Exception as e:
            print(f"❌ Ошибка: {e}")

    def search_by_name(self):
        print("\n🔍 ПОИСК ПО ИМЕНИ ПИТОМЦА")
        print("-" * 40)

        name = input("Введите имя питомца: ").strip().lower()
        if not name:
            print("❌ Имя не может быть пустым!")
            return

        results = [r for r in self.records if name in r.питомец.lower()]

        if results:
            print(f"\n✅ Найдено {len(results)} записей:")
            for record in results:
                print(record)
        else:
            print(f"❌ Питомцы с именем '{name}' не найдены!")

    def filter_by_type(self):
        print("\n🔍 ФИЛЬТР ПО ТИПУ ПИТОМЦА")
        print("-" * 40)

        print("Доступные типы:")
        types = set(r.тип for r in self.records)
        for t in sorted(types):
            print(f"  - {t}")

        type_filter = input("\nВведите тип для фильтрации: ").strip().lower()
        if not type_filter:
            print("❌ Тип не может быть пустым!")
            return

        results = [r for r in self.records if type_filter in r.тип.lower()]

        if results:
            print(f"\n✅ Найдено {len(results)} записей типа '{type_filter}':")
            for record in results:
                print(record)
        else:
            print(f"❌ Питомцы типа '{type_filter}' не найдены!")

    def show_statistics(self):
        print("\n📊 СТАТИСТИКА")
        print("=" * 60)

        if not self.records:
            print("📭 Нет записей для статистики")
            return

        print(f"📋 Всего записей: {len(self.records)}")

        types_count = {}
        for r in self.records:
            types_count[r.тип] = types_count.get(r.тип, 0) + 1

        print("\n📌 По типам питомцев:")
        for type_name, count in sorted(types_count.items()):
            print(f"  {type_name}: {count}")

        with_visits = sum(1 for r in self.records if r.визиты and r.визиты != "Нет запланированных")
        print(f"\n🏥 Записей с визитами: {with_visits}")

        no_notes = sum(1 for r in self.records if r.заметка == "Нет заметок")
        print(f"📝 Записей без заметок: {no_notes}")

        print("=" * 60)


def show_menu():
    print("\n" + "=" * 60)
    print("🐾 УХОД ЗА ДОМАШНИМИ ЖИВОТНЫМИ 🐾")
    print("=" * 60)
    print("1. 📋 Показать все записи")
    print("2. ➕ Добавить запись")
    print("3. ✏️ Редактировать запись")
    print("4. 🗑️ Удалить запись")
    print("5. 🔍 Поиск по имени питомца")
    print("6. 🔍 Фильтр по типу питомца")
    print("7. 📊 Статистика")
    print("8. 💾 Сохранить данные")
    print("0. 🚪 Выход")
    print("=" * 60)


def main():
    print("\n🐾 ДОБРО ПОЖАЛОВАТЬ В СИСТЕМУ УХОДА ЗА ПИТОМЦАМИ! 🐾")

    manager = PetCareManager()

    while True:
        show_menu()

        choice = input("Выберите действие (0-8): ").strip()

        if choice == '1':
            manager.show_all()

        elif choice == '2':
            manager.add_record()

        elif choice == '3':
            manager.edit_record()

        elif choice == '4':
            manager.delete_record()

        elif choice == '5':
            manager.search_by_name()

        elif choice == '6':
            manager.filter_by_type()

        elif choice == '7':
            manager.show_statistics()

        elif choice == '8':
            manager.save_data()

        elif choice == '0':
            print("\n👋 Спасибо за использование! До свидания!")
            break

        else:
            print("❌ Неверный выбор! Пожалуйста, введите число от 0 до 8")

        input("\n⏹️ Нажмите Enter для продолжения...")

if __name__ == "__main__":
    main()