name = input('Nhập tên bệnh nhân:')
birthday = int(input('Nhập ngày sinh:'))
Number_of_days_sick = int(input('Nhập số ngày bị bệnh:'))
body_temperature = int(input('Nhập nhiệt độ cơ thể:'))
expense = float(input('Nhập chi phí:'))


if name == '':
    print('tên không được trể trống')
else:
    print('tên; ', name)


if 1900 <= birthday <= 2026:
    print('Ngày sinh:', birthday)
else:
    print('Ngày sinh không hợp lệ')


if Number_of_days_sick >= 0:
    if Number_of_days_sick and body_temperature >= 38:
        print('Tình trạng: Nguy hiểm')
        if birthday >= 60:
            print('Cấp cứu')
        else:
            print('Ưu tiên cao')
    print('Số ngày bị bệnh: ', Number_of_days_sick)
else:
    print('Số ngày không hợp lệ')


if 30 <= body_temperature <= 45:
    print('Nhiệt độ cơ thể: ', body_temperature)
    if body_temperature >= 38:
        print('Nhiệt độ: Sốt cao')
    elif body_temperature >= 37.5:
        print('Nhiệt độ: sốt nhẹ')
    else:
        print('Nhiệt độ: Bình thường')
else:
    print('Nhiệt độ: hông hợp lệ')


if expense > 0:
    print('Chi phí: ', expense)
    if expense >= 500000:
        print('Chi phí: Cao')
    else:
        print('Chi phí: Thấp')
else:
    print('Chi phí không hợp lệ')



