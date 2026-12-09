# TODO Найдите количество книг, которое можно разместить на дискете
ves_knigi_v_baitah = 100*50*25*4
ves_disketi_v_baitah = 1.44*1024*1024
kolichestvo_knig = int(ves_disketi_v_baitah//ves_knigi_v_baitah)
print("Количество книг, помещающихся на дискету:", kolichestvo_knig)
