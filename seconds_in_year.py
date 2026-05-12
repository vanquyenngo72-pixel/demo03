# BMI 計算程式
# BMI = 體重(kg) / 身高(m)^2

height_cm = float(input("請輸入身高（公分）: "))
weight_kg = float(input("請輸入體重（公斤）: "))

height_m = height_cm / 100
bmi = weight_kg / (height_m ** 2)

print(f"\nBMI 值：{bmi:.2f}")

if bmi < 18.5:
    print("體重狀態：過輕")
elif bmi < 24:
    print("體重狀態：正常")
elif bmi < 27:
    print("體重狀態：過重")
else:
    print("體重狀態：肥胖")