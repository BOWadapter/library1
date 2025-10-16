from typing import List, Optional, Dict
from models import Book, Member

# Clase que gestiona toda la lógica de la biblioteca
class Library:
    def __init__(self):
        # Lista de libros en la biblioteca
        self.books: List[Book] = []
        # Lista de miembros registrados
        self.members: List[Member] = []
        # Diccionario de préstamos: book_id -> member_id
        self._loans: dict[int, int] = {}

        self._next_book_id = 1
        self._next_member_id = 1

    #Crear Libros
    def add_book(self, title: str, author: str, year: int) -> Book:
        book = Book(book_id=self._next_book_id, title=title, author=author, year=year)
        self._next_book_id += 1
        self.books.append(book)
        return book
    
    #Buscar Libros
    def search_books(self, query:str) -> List[Book]:
        q = query.lower()
        return [b for b in self.books if q in b.title.lower() or q in b.author.lower()]

    #crear Miembros