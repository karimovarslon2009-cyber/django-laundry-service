"""Kir yuvish xizmati: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'laundry-service',
 'title': 'Kir yuvish xizmati',
 'category': 'Yuvish, dazmollash va kimyoviy tozalash',
 'color': '#0a8fb0',
 'hero': 'Kiyimingizni olib ketamiz, toza va dazmollangan holda qaytaramiz',
 'description': 'Uydan olib ketish va yetkazish bilan kir yuvish, dazmollash, kimyoviy tozalash, gilam va parda yuvish. Har bir buyumni yorlig‘iga '
                'qarab yuvamiz.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Har kuni, 08:00–21:00',
 'fonts': 'family=Varela+Round&family=Nunito:wght@400;600;700',
 'payments': True,
 'has_script': False,
 'labels': {'catalog': 'Narxlar',
            'cta': 'Kuryer chaqirish',
            'item': 'Buyurtma',
            'contact': 'Kuryer chaqirish',
            'contact_text': 'Xizmat, taxminiy miqdor, sana va manzilni yozing. Kuryer kelishdan oldin qo‘ng‘iroq qiladi.',
            'catalog_text': 'Narxlar bir kilogramm yoki bir dona uchun. 100 000 so‘mdan yuqori buyurtmada olib ketish bepul.',
            'details': 'Buyurtma',
            'submit': 'Kuryer chaqirish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Qabul punktiga keltirsangiz ham bo‘ladi',
            'visit_text': 'Ertalab topshirsangiz, kechqurun tayyor.',
            'search': 'Ko‘ylak, gilam, parda...',
            'note': ''},
 'items': [('Kundalik kir', 'Yuvish, quritish va taxlash.', '18 000 so‘m / kg', 'Yuvish', '24 soat'),
           ('Ko‘ylak dazmollash', 'Ilgichda qaytariladi.', '12 000 so‘m', 'Dazmollash', 'dona'),
           ('Kostyum kimyoviy tozalash', 'Pidjak va shim.', '90 000 so‘m', 'Kimyoviy tozalash', '2 kun'),
           ('Palto', 'Jun yoki kashemir.', '110 000 so‘m', 'Kimyoviy tozalash', '3 kun'),
           ('Gilam yuvish', 'Olib ketish va qaytarish bilan.', '25 000 so‘m / m²', 'Uy buyumlari', '3 kun'),
           ('Parda', 'Yuvish va dazmollash.', '20 000 so‘m / m', 'Uy buyumlari', '2 kun')],
 'faq': [('Kiyim buzilsa nima bo‘ladi?', 'Qabulda buyum holatini yozib olamiz. Bizning aybimiz bilan buzilsa, kelishilgan qiymatini qoplaymiz.'),
         ('Dog‘ ketadimi?', 'Ko‘p dog‘ ketadi. Eski yoki noma’lum dog‘lar haqida qabulda ochiq aytamiz.'),
         ('Qancha vaqtda tayyor?', 'Oddiy kir 24 soatda, kimyoviy tozalash 2–3 kunda. Shoshilinch xizmat bor.')]}
