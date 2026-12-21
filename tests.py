import pytest

from main import BooksCollector


class TestBooksCollector:

    # add_new_book: добавление книги с проверкой длины названия
    @pytest.mark.parametrize(
        'name, expected_result',
        [
            ('Гордость и предубеждение', True),  # обычное название
            ('', False),                          # 0 символов — нельзя
            ('Г', True),                          # 1 символ — граница
            ('Г' * 40, True),                     # 40 символов — граница
            ('Г' * 41, False),                    # 41 символ — уже нельзя
        ]
    )
    def test_add_new_book_name(self, name, expected_result):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert (name in collector.books_genre) is expected_result

    def test_add_new_book_twice_not_duplicated(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение')
        collector.add_new_book('Гордость и предубеждение')
        assert len(collector.books_genre) == 1

    # у добавленной книги нет жанра
    def test_new_book_has_no_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение')
        assert collector.get_book_genre('Гордость и предубеждение') == ''

    # set_book_genre: валидный жанр устанавливается для существующей книги
    def test_set_book_genre_valid(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение')
        collector.set_book_genre('Гордость и предубеждение', 'Детективы')
        assert collector.get_book_genre('Гордость и предубеждение') == 'Детективы'

    # жанр не из списка genre — жанр книги не меняется
    def test_set_book_genre_not_in_genre_list(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение')
        collector.set_book_genre('Гордость и предубеждение', 'Роман')
        assert collector.get_book_genre('Гордость и предубеждение') == ''

    # книги нет в books_genre — get_book_genre возвращает None
    def test_set_book_genre_book_not_added(self):
        collector = BooksCollector()
        collector.set_book_genre('Несуществующая книга', 'Детективы')
        assert collector.get_book_genre('Несуществующая книга') is None

    # get_books_with_specific_genre: из нескольких книг выбираем по жанру
    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение')
        collector.add_new_book('Оно')
        collector.set_book_genre('Гордость и предубеждение', 'Комедии')
        collector.set_book_genre('Оно', 'Ужасы')
        assert collector.get_books_with_specific_genre('Ужасы') == ['Оно']

    # get_books_genre возвращает текущий словарь
    def test_get_books_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение')
        assert collector.get_books_genre() == {'Гордость и предубеждение': ''}

    # книги с возрастным рейтингом не попадают в список для детей
    def test_get_books_for_children(self):
        collector = BooksCollector()
        collector.add_new_book('Король Лев')
        collector.add_new_book('Оно')
        collector.set_book_genre('Король Лев', 'Мультфильмы')
        collector.set_book_genre('Оно', 'Ужасы')
        assert collector.get_books_for_children() == ['Король Лев']

    # add_book_in_favorites: книга добавляется и видна в списке
    def test_add_book_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение')
        collector.add_book_in_favorites('Гордость и предубеждение')
        assert collector.get_list_of_favorites_books() == ['Гордость и предубеждение']

    # повторное добавление и добавление несуществующей книги
    @pytest.mark.parametrize(
        'name, expected_favorites',
        [
            ('Гордость и предубеждение', ['Гордость и предубеждение']),  # дубликат не добавится
            ('Несуществующая книга', ['Гордость и предубеждение'])       # её нет в books_genre — не добавится
        ]
    )
    def test_add_book_in_favorites_edge_cases(self, name, expected_favorites):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение')
        collector.add_book_in_favorites('Гордость и предубеждение')
        collector.add_book_in_favorites(name)
        assert collector.get_list_of_favorites_books() == expected_favorites

    # delete_book_from_favorites: удаляем существующую и несуществующую
    @pytest.mark.parametrize(
        'name_to_delete, expected_favorites',
        [
            ('Гордость и предубеждение', []),
            ('Несуществующая книга', ['Гордость и предубеждение'])  # удаление не меняет список
        ]
    )
    def test_delete_book_from_favorites(self, name_to_delete, expected_favorites):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение')
        collector.add_book_in_favorites('Гордость и предубеждение')
        collector.delete_book_from_favorites(name_to_delete)
        assert collector.get_list_of_favorites_books() == expected_favorites
