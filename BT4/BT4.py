

age = int(input('Nhập tuổi:'))
Systolic_Blood_Pressure = int(input('Nhập huyết áp tâm thu:'))
Blood_Sugar = int(input('Nhập đường huyết:'))

if 75 > age and 90 < Systolic_Blood_Pressure < 140 and 150 > Blood_Sugar:
    print('Đủ điều kiện phẫu thuật') 
else:
    print('Từ chối phẫu thuật')
    print('---Yêu cầu---')
    print('age dưới 75 ')
    print('Systolic_Blood_Pressure từ 90 -> 140')
    print('Blood_Sugar dưới 150')

