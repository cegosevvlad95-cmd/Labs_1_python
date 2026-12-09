numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]

# TODO заменить значение пропущенного элемента средним арифметическим
missing_number = numbers[4]
summa_chisel = sum(numbers[:4]+numbers[5:])
kolichestvo = len(numbers)
missing_number = summa_chisel/kolichestvo
numbers[4] = missing_number
print("Измененный список:", numbers)
