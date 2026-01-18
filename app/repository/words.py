import random
from settings import settings


class Words:
    spy = 'Шпион'

    def __init__(self):
        self.locations = [
            "Орбитальная станция", "Атомный ледокол", "Подводная лодка", "Казино Рояль",
            "Секретный бункер", "Посольство", "Пассажирский самолет", "Круизный лайнер",
            "Горнолыжный курорт", "Восточный экспресс", "Оперный театр", "Музей Лувр",
            "Орбитальный отель", "Арктическая станция", "Заброшенная психбольница",
            "Военная база", "Космодром", "Ночной клуб", "Библиотека Ватикана",
            "Парк аттракционов", "Торговый центр", "Киностудия", "Тюрьма строгого режима",
            "Пиратский корабль", "Средневековый замок", "Овощебаза", "Станция метро",
            "Рок-фестиваль", "Зоопарк", "Завод по производству роботов", "Школа магии",
            "Полицейский участок", "Раскопки пирамид", "Международный аэропорт",
            "Офис IT-корпорации", "Телестудия", "Бутик модной одежды", "Химическая лаборатория",
            "Деревня викингов", "Цветочная оранжерея", "Подземная парковка", "Авианосец",
            "Шахматный турнир", "Морской порт", "Буровая платформа", "Отель в Лас-Вегасе",
            "Кондитерская фабрика", "Ипподром", "Рыцарский турнир", "База на Луне"
        ]
        self.footballers = [
            "Kylian Mbappe", "Erling Haaland", "Lionel Messi", "Cristiano Ronaldo",
            "Vinicius Junior", "Jude Bellingham", "Lamine Yamal", "Harry Kane",
            "Mohamed Salah", "Rodri", "Bukayo Saka", "Florian Wirtz",
            "Cole Palmer", "Robert Lewandowski", "Kevin De Bruyne", "Jamal Musiala",
            "Antoine Griezmann", "Virgil van Dijk", "Lautaro Martinez", "Rafael Leao",
            "Phil Foden", "Pedri", "Bruno Fernandes", "Alisson Becker",
            "Thibaut Courtois", "Achraf Hakimi", "Theo Hernandez", "Victor Osimhen",
            "Khvicha Kvaratskhelia", "Declan Rice", "Eduardo Camavinga", "Gavi",
            "Pau Cubarsi", "Mike Maignan", "Emiliano Martinez", "Alexis Mac Allister",
            "Joshua Kimmich", "Leroy Sane", "Martin Odegaard", "William Saliba",
            "Ruben Dias", "Darwin Nunez", "Luis Diaz", "Raphinha",
            "Jadon Sancho", "Nico Williams", "Endrick", "Ousmane Dembele",
            "Julian Alvarez", "Abdukodir Khusanov", "Bernardo Silva", "Federico Valverde",
            "Trent Alexander-Arnold", "Jan Oblak", "Luka Modric", "Ilkay Gundogan",
            "Marcus Rashford", "Son Heung-min", "Alphonso Davies", "Gabriel Magalhaes",
            "Alessandro Bastoni", "Nicolo Barella", "Dusan Vlahovic", "Viktor Gyokeres",
            "Kobbie Mainoo", "Arda Guler", "Warren Zaire-Emery", "Xavi Simons",
            "Alejandro Garnacho", "Joao Neves", "Josko Gvardiol", "Ederson",
            "Eder Militao", "Ronald Araujo", "Jules Kounde", "Jeremie Frimpong",
            "Alejandro Grimaldo", "Douglas Luiz", "Bruno Guimaraes", "Lucas Paqueta",
            "Heung-min Son", "Alexander Isak", "Ollie Watkins", "Dominic Solanke",
            "Serhou Guirassy", "Lois Openda", "Benjamin Sesko", "Kenan Yildiz",
            "Mathys Tel", "Harvey Elliott", "Rico Lewis", "Levi Colwill",
            "Micky van de Ven", "Destiny Udogie", "Pedro Neto", "Anthony Gordon",
            "Dani Olmo", "Fabian Ruiz", "Mikel Merino", "Vitinha"
        ]
        self.pool = self._generate_pool()

    def categories(self):
        return [name for name, value in vars(self).items()]

    def _generate_pool(self):
        pool = []
        for category in settings.categories:
            data = getattr(self, category)
            pool.extend(data)
        return pool

    def get(self):
        return random.choice(self.pool)


words = Words()
print(words.pool)
