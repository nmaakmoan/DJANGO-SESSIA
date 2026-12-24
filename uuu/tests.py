from django.test import TestCase

from django.urls import reverse

from .models import Author, Book


class BookPagesTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.pushkin = Author.objects.create(name="Александр Пушкин")
        cls.tolstoy = Author.objects.create(name="Лев Толстой")
        Book.objects.create(
            title="Евгений Онегин",
            year=1833,
            author=cls.pushkin,
        )
        Book.objects.create(
            title="Капитанская дочка",
            year=1836,
            author=cls.pushkin,
        )
        Book.objects.create(
            title="Война и мир",
            year=1869,
            author=cls.tolstoy,
        )

    def test_book_list_displays_book_year_and_author(self):
        response = self.client.get(reverse("book_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Евгений Онегин")
        self.assertContains(response, "1833")
        self.assertContains(response, "Александр Пушкин")

    def test_book_list_searches_title_case_insensitively(self):
        Book.objects.create(
            title="the quiet river",
            year=2020,
            author=self.tolstoy,
        )
        response = self.client.get(reverse("book_list"), {"q": "QUIET"})

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "Капитанская дочка")
        self.assertNotContains(response, "Война и мир")

    def test_author_page_displays_all_of_the_authors_books(self):
        response = self.client.get(
            reverse("author_detail", args=[self.pushkin.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "Война и мир")

    def test_unknown_author_returns_not_found(self):
        response = self.client.get(reverse("author_detail", args=[999]))

        self.assertEqual(response.status_code, 404)
