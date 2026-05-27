for i in range(1,6):
    guess = int(input(f"lượt đoán thứ {i} - Nhập số của bạn: "))
    if guess ==  77:
        print("chúc mừng bạn đã chiến thắng")
        break
    elif guess > 77:
        print("số may mắn nhỏ hơn số dự đoán")
    else:
        print("số may mắn lớn hơn số dự đoán")
if guess != 77:
    print("bạn đã hết lượt chơi")

print("trò chơi kết thúc")    
