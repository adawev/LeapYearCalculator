year = input('Yilni kiriting:')
year = int(year)

if year % 4 ==0 and year % 100 != 0:
    print('kabisa')
elif year % 400 == 0:
    print('kabisa')
else:
    print('kabisa emas')
