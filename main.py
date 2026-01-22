"""
Скрипт для заполнения базы данных тестовыми данными
Запуск: python manage.py shell < populate_db.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE','mysite.settings')
django.setup()


"""
Скрипт для заполнения базы данных тестовыми данными
Запуск: python manage.py shell < populate_db.py
"""

from django.contrib.auth import get_user_model
from airbnb_app.models import City, Rules, Guest, Property, PropertyImage, Booking, Review
from datetime import date, timedelta

UserProfile = get_user_model()

# Очистка существующих данных (опционально)
print("Очистка базы данных...")
Property.objects.all().delete()
Booking.objects.all().delete()
Review.objects.all().delete()
City.objects.all().delete()
Rules.objects.all().delete()
Guest.objects.all().delete()
UserProfile.objects.filter(is_superuser=False).delete()

print("Создание городов...")
cities_data = [
    {'city_name': 'Bishkek', 'city_name_ru': 'Бишкек', 'city_name_en': 'Bishkek'},
    {'city_name': 'Osh', 'city_name_ru': 'Ош', 'city_name_en': 'Osh'},
    {'city_name': 'Jalal-Abad', 'city_name_ru': 'Джалал-Абад', 'city_name_en': 'Jalal-Abad'},
    {'city_name': 'Karakol', 'city_name_ru': 'Каракол', 'city_name_en': 'Karakol'},
    {'city_name': 'Tokmok', 'city_name_ru': 'Токмок', 'city_name_en': 'Tokmok'},
]

cities = []
for city_data in cities_data:
    city = City.objects.create(**city_data)
    cities.append(city)
    print(f"  ✓ Создан город: {city.city_name}")

print("\nСоздание правил...")
rules_data = [
    {'rules': 'no_smoking', 'rules_ru': 'no_smoking', 'rules_en': 'no_smoking'},
    {'rules': 'pets_allowed', 'rules_ru': 'pets_allowed', 'rules_en': 'pets_allowed'},
    {'rules': 'etc', 'rules_ru': 'etc', 'rules_en': 'etc'},
]

rules_list = []
for rule_data in rules_data:
    rule = Rules.objects.create(**rule_data)
    rules_list.append(rule)
    print(f"  ✓ Создано правило: {rule.rules}")

print("\nСоздание гостей...")
guests_data = [
    {'guest_name': 'Azamat Karimov', 'guest_name_ru': 'Азамат Каримов', 'guest_name_en': 'Azamat Karimov'},
    {'guest_name': 'Ainura Sultanova', 'guest_name_ru': 'Айнура Султанова', 'guest_name_en': 'Ainura Sultanova'},
    {'guest_name': 'Nurlan Toktomushev', 'guest_name_ru': 'Нурлан Токтомушев', 'guest_name_en': 'Nurlan Toktomushev'},
    {'guest_name': 'Elena Ivanova', 'guest_name_ru': 'Елена Иванова', 'guest_name_en': 'Elena Ivanova'},
    {'guest_name': 'Bakyt Orozov', 'guest_name_ru': 'Бакыт Орозов', 'guest_name_en': 'Bakyt Orozov'},
]

guests = []
for guest_data in guests_data:
    guest = Guest.objects.create(**guest_data)
    guests.append(guest)
    print(f"  ✓ Создан гость: {guest.guest_name}")

print("\nСоздание пользователей (владельцев)...")
users_data = [
    {
        'username': 'host_aigerim',
        'email': 'aigerim@example.com',
        'first_name': 'Айгерим',
        'last_name': 'Токтогулова',
        'role': 'host',
        'phone_number': '+996555123456'
    },
    {
        'username': 'host_marat',
        'email': 'marat@example.com',
        'first_name': 'Марат',
        'last_name': 'Асанов',
        'role': 'host',
        'phone_number': '+996777234567'
    },
    {
        'username': 'host_dinara',
        'email': 'dinara@example.com',
        'first_name': 'Динара',
        'last_name': 'Жумабаева',
        'role': 'host',
        'phone_number': '+996505345678'
    },
    {
        'username': 'guest_user1',
        'email': 'guest1@example.com',
        'first_name': 'Жанар',
        'last_name': 'Кадырова',
        'role': 'guest',
        'phone_number': '+996700456789'
    },
    {
        'username': 'guest_user2',
        'email': 'guest2@example.com',
        'first_name': 'Темирлан',
        'last_name': 'Эрдинов',
        'role': 'guest',
        'phone_number': '+996550567890'
    },
]

users = []
for user_data in users_data:
    user = UserProfile.objects.create_user(
        username=user_data['username'],
        email=user_data['email'],
        password='password123',
        first_name=user_data['first_name'],
        last_name=user_data['last_name'],
        role=user_data['role'],
        phone_number=user_data['phone_number']
    )
    users.append(user)
    print(f"  ✓ Создан пользователь: {user.username} ({user.role})")

hosts = [u for u in users if u.role == 'host']
guest_users = [u for u in users if u.role == 'guest']

print("\nСоздание объектов недвижимости...")
properties_data = [
    {
        'title': 'Cozy Apartment in Center',
        'title_ru': 'Уютная квартира в центре',
        'title_en': 'Cozy Apartment in Center',
        'description': 'Modern apartment with beautiful city views, close to all amenities',
        'description_ru': 'Современная квартира с красивым видом на город, рядом со всеми удобствами',
        'description_en': 'Modern apartment with beautiful city views, close to all amenities',
        'price_per_night': 3500,
        'city': cities[0],  # Bishkek
        'address': 'Chui Ave 125',
        'address_ru': 'пр. Чуй 125',
        'address_en': 'Chui Ave 125',
        'property_type': 'apartment',
        'property_type_ru': 'квартира',
        'property_type_en': 'apartment',
        'max_guests': 4,
        'max_bedrooms': 2,
        'max_bathrooms': 1,
        'owner': hosts[0],
        'is_active': True
    },
    {
        'title': 'Luxury House near Issyk-Kul',
        'title_ru': 'Роскошный дом возле Иссык-Куля',
        'title_en': 'Luxury House near Issyk-Kul',
        'description': 'Spacious house with mountain views and private garden',
        'description_ru': 'Просторный дом с видом на горы и частным садом',
        'description_en': 'Spacious house with mountain views and private garden',
        'price_per_night': 8000,
        'city': cities[3],  # Karakol
        'address': 'Gagarin Street 45',
        'address_ru': 'ул. Гагарина 45',
        'address_en': 'Gagarin Street 45',
        'property_type': 'house',
        'property_type_ru': 'дом',
        'property_type_en': 'house',
        'max_guests': 8,
        'max_bedrooms': 4,
        'max_bathrooms': 3,
        'owner': hosts[1],
        'is_active': True
    },
    {
        'title': 'Studio in Osh',
        'title_ru': 'Студия в Оше',
        'title_en': 'Studio in Osh',
        'description': 'Compact and comfortable studio for solo travelers or couples',
        'description_ru': 'Компактная и удобная студия для одиноких путешественников или пар',
        'description_en': 'Compact and comfortable studio for solo travelers or couples',
        'price_per_night': 2000,
        'city': cities[1],  # Osh
        'address': 'Lenin Street 78',
        'address_ru': 'ул. Ленина 78',
        'address_en': 'Lenin Street 78',
        'property_type': 'studio',
        'property_type_ru': 'студия',
        'property_type_en': 'studio',
        'max_guests': 2,
        'max_bedrooms': 1,
        'max_bathrooms': 1,
        'owner': hosts[2],
        'is_active': True
    },
    {
        'title': 'Family Apartment',
        'title_ru': 'Семейная квартира',
        'title_en': 'Family Apartment',
        'description': 'Perfect for families with children, playground nearby',
        'description_ru': 'Идеально для семей с детьми, рядом детская площадка',
        'description_en': 'Perfect for families with children, playground nearby',
        'price_per_night': 4500,
        'city': cities[0],  # Bishkek
        'address': 'Manas Ave 89',
        'address_ru': 'пр. Манаса 89',
        'address_en': 'Manas Ave 89',
        'property_type': 'apartment',
        'property_type_ru': 'квартира',
        'property_type_en': 'apartment',
        'max_guests': 5,
        'max_bedrooms': 3,
        'max_bathrooms': 2,
        'owner': hosts[0],
        'is_active': True
    },
    {
        'title': 'Mountain View House',
        'title_ru': 'Дом с видом на горы',
        'title_en': 'Mountain View House',
        'description': 'Beautiful house with panoramic mountain views and terrace',
        'description_ru': 'Красивый дом с панорамным видом на горы и террасой',
        'description_en': 'Beautiful house with panoramic mountain views and terrace',
        'price_per_night': 6500,
        'city': cities[2],  # Jalal-Abad
        'address': 'Toktogul Street 12',
        'address_ru': 'ул. Токтогула 12',
        'address_en': 'Toktogul Street 12',
        'property_type': 'house',
        'property_type_ru': 'дом',
        'property_type_en': 'house',
        'max_guests': 6,
        'max_bedrooms': 3,
        'max_bathrooms': 2,
        'owner': hosts[1],
        'is_active': True
    },
    {
        'title': 'Downtown Studio',
        'title_ru': 'Студия в центре города',
        'title_en': 'Downtown Studio',
        'description': 'Modern studio in the heart of the city, walking distance to shops',
        'description_ru': 'Современная студия в самом центре города, рядом с магазинами',
        'description_en': 'Modern studio in the heart of the city, walking distance to shops',
        'price_per_night': 2500,
        'city': cities[4],  # Tokmok
        'address': 'Frunze Street 34',
        'address_ru': 'ул. Фрунзе 34',
        'address_en': 'Frunze Street 34',
        'property_type': 'studio',
        'property_type_ru': 'студия',
        'property_type_en': 'studio',
        'max_guests': 2,
        'max_bedrooms': 1,
        'max_bathrooms': 1,
        'owner': hosts[2],
        'is_active': True
    },
]

properties = []
for prop_data in properties_data:
    prop = Property.objects.create(**prop_data)
    # Добавляем правила
    prop.rules.add(rules_list[0])  # no_smoking для всех
    if prop.property_type == 'house':
        prop.rules.add(rules_list[1])  # pets_allowed для домов
    properties.append(prop)
    print(f"  ✓ Создана недвижимость: {prop.title}")

print("\nСоздание бронирований...")
bookings_data = [
    {
        'property': properties[0],
        'quest': guest_users[0],
        'check_in': date.today() + timedelta(days=5),
        'check_out': date.today() + timedelta(days=8),
        'status': 'approved'
    },
    {
        'property': properties[1],
        'quest': guest_users[1],
        'check_in': date.today() + timedelta(days=10),
        'check_out': date.today() + timedelta(days=17),
        'status': 'pending'
    },
    {
        'property': properties[2],
        'quest': guest_users[0],
        'check_in': date.today() - timedelta(days=15),
        'check_out': date.today() - timedelta(days=12),
        'status': 'approved'
    },
    {
        'property': properties[3],
        'quest': guest_users[1],
        'check_in': date.today() + timedelta(days=20),
        'check_out': date.today() + timedelta(days=25),
        'status': 'approved'
    },
    {
        'property': properties[4],
        'quest': guest_users[0],
        'check_in': date.today() + timedelta(days=2),
        'check_out': date.today() + timedelta(days=4),
        'status': 'cancelled'
    },
]

bookings = []
for booking_data in bookings_data:
    booking = Booking.objects.create(**booking_data)
    bookings.append(booking)
    print(f"  ✓ Создано бронирование: {booking.property.title} ({booking.status})")

print("\nСоздание отзывов...")
reviews_data = [
    {
        'property': properties[0],
        'rating': 5,
        'guest': guests[0]
    },
    {
        'property': properties[1],
        'rating': 4,
        'guest': guests[1]
    },
    {
        'property': properties[2],
        'rating': 5,
        'guest': guests[2]
    },
    {
        'property': properties[3],
        'rating': 4,
        'guest': guests[3]
    },
    {
        'property': properties[4],
        'rating': 5,
        'guest': guests[4]
    },
]

reviews = []
for review_data in reviews_data:
    review = Review.objects.create(**review_data)
    reviews.append(review)
    print(f"  ✓ Создан отзыв: {review.property.title} - {review.rating} звезд")

print("\n" + "="*50)
print("✓ База данных успешно заполнена!")
print("="*50)
print(f"\nСоздано:")
print(f"  • Городов: {len(cities)}")
print(f"  • Правил: {len(rules_list)}")
print(f"  • Гостей: {len(guests)}")
print(f"  • Пользователей: {len(users)}")
print(f"  • Объектов недвижимости: {len(properties)}")
print(f"  • Бронирований: {len(bookings)}")
print(f"  • Отзывов: {len(reviews)}")
print("\nДанные для входа:")
print("  Username: host_aigerim | Password: password123")
print("  Username: host_marat | Password: password123")
print("  Username: guest_user1 | Password: password123")