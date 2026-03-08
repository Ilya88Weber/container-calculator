import math

# размеры контейнера 40HC (мм)
container_length = 12032
container_width = 2350
container_height = 2690

print("Расчет загрузки контейнера 40HC")

# ввод данных груза
box_length = int(input("Длина коробки (мм): "))
box_width = int(input("Ширина коробки (мм): "))
box_height = int(input("Высота коробки (мм): "))
total_boxes = int(input("Количество коробок: "))

# расчет вместимости
boxes_l = container_length // box_length
boxes_w = container_width // box_width
boxes_h = container_height // box_height

max_boxes = boxes_l * boxes_w * boxes_h

containers_needed = math.ceil(total_boxes / max_boxes)

print("\nРезультат:")
print("Коробок помещается в контейнер:", max_boxes)
print("Необходимо контейнеров:", containers_needed)