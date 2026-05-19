print("=== BLOOD DONOR SCREENING SYSTEM ===")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))
# code cũ sai em sửa lại ở đây
# nếu đủ từ 18 tuổi và cân nặng từ 50kg trở lên thì đủ điều kiện hiến máu
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
# nếu không đủ tuổi thì chưa đủ tuổi hiến máu
elif donor_age < 18:
    print("không đủ tuổi ")
# nếu không đủ cân nặng thì không đủ cân nặng hiến máu
elif donor_weight < 50:
    print("không đủ cân nặng")
# các trường hợp còn lại sẽ không đủ điều kiện
else:
    print("Result: NOT ELIGIBLE.")
# giải thích 
# ở phần nếu đủ 18 và 50kg trở lên sẽ đủ nhưng bài cũ dùng or nên bị sai logic đề bài când 2 điều kiện trên chứ không phải 1 trong 2
# em đã thêm 2 phần để test dưới 18 tuổi và dưới 50 để test 
# em đã thay or bằng and vào logic trên để có thể test đáp ứng đồng thời 2 điều kiêunj nếu không sẽ không được hiến máu