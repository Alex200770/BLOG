# import os
# import django
#
# from faker import Faker
#
# from decimal import Decimal
#
# from task.models import Book
#
# os.environ.setdefault("DJANGO_SETTINGS_MODULE", "django_overview.settings")
# django.setup()
#
# fake = Faker()
#
# def seed_books(number: int = 10) -> None:
#     for _ in range(number):
#         faka_title = fake.name()
#         faka_author = faker.first_name()
#         faka_price = fake.price()
#
#         Book.objects.create(title=title, author=face_author, price=face_price)
#
# if __name__ == '__main__':
#     seed_books(number=1)
#     seed_books(number=2)

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_overview.settings')

django.setup()

from django_seed import Seed
from posts.models import Post
from django.utils import timezone

def seed_posts(number: int = 30) -> None:
    seeder = Seed.seeder()

    for _ in range(number):
        title = seeder.faker.sentence()
        author = seeder.faker.name()
        content = seeder.faker.text(max_nb_chars=50)

        seeder.add_entity(
            Post,
            1,
            {
                'title': title,
                'author': author,
                'content': content,
                'publish_date': timezone.now(),
            }
        )

        seeder.execute()
        seeder = Seed.seeder()

if __name__ == '__main__':
    seed_posts(number=30)
