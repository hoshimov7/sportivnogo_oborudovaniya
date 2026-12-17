
from django.shortcuts import render
from django.db import transaction
from .models import Warehouse
import csv
from decimal import Decimal


def sklad(request):
    post = Warehouse.objects.all()
    return render(request, 'thinks/sklad_list.html', {'post': post})


def upload_file(request):
    message = ""

    if request.method == "POST":
        file = request.FILES.get('file')

        if not file or not file.name.endswith('.txt'):
            message = "Пожалуйста, выберите текстовый файл."
        else:
            try:
                content = file.read().decode('utf-8').splitlines()
                objects = []

                for row in csv.reader(content):
                    if not row:
                        continue

                    code, name, count, price, ostatok = [
                        x.strip() for x in row
                    ]

                    objects.append(
                        Warehouse(
                            code_obo=code,
                            name=name,
                            count=int(count),
                            price=Decimal(price),
                            ostatok=ostatok
                        )
                    )

                # Barcha obyektlar bir vaqtda saqlanadi
                with transaction.atomic():
                    Warehouse.objects.bulk_create(objects)

                message = f"{len(objects)} ta qo'shildi. Файл успешно загружен."

            except Exception as e:
                message = f"Ошибка при обработке файла: {str(e)}"

    return render(
        request,
        'thinks/upload_file.html',
        {'message': message}
    )
