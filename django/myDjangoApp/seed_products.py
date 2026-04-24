from store.models import Product

products = [
    ('Wireless Headphones', 'High quality sound with noise cancellation.', 1299, 15),
    ('Smartphone Stand', 'Adjustable desk stand for phones and tablets.', 299, 30),
    ('USB-C Hub', '7-in-1 hub with HDMI, USB 3.0 and card reader.', 899, 20),
    ('Mechanical Keyboard', 'Compact TKL keyboard with blue switches.', 2499, 10),
    ('Webcam HD 1080p', 'Full HD webcam with built-in microphone.', 1599, 12),
    ('Mouse Pad XL', 'Extra large desk mat, non-slip base.', 399, 25),
]

for name, desc, price, stock in products:
    obj, created = Product.objects.get_or_create(
        name=name,
        defaults={'description': desc, 'price': price, 'stock': stock}
    )
    status = 'Created' if created else 'Already exists'
    print(status + ': ' + obj.name)
