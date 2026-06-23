print('--- برنامه مدیریت هزینه ---')

# لیست ذخیره هزینه‌ها
# tamam_hazine_karbar: List to store all user expenses
tamam_hazine_karbar = []

while True:
    # دریافت انتخاب کاربر
    # vorodi_karbar: User's choice/input
    vorodi_karbar = int(input('\n1: ثبت هزینه | 2: نمایش لیست و جمع کل | 3: خروج\nانتخاب شما: '))

    if vorodi_karbar == 1:
        # دریافت نام و مبلغ هزینه
        # name_kar: Name of the expense item
        # mablagh_kar: Amount of the expense item
        name_kar = input('نام هزینه: ')
        mablagh_kar = float(input('هزینه را وارد کنید: '))
        
        print(f'✅ {name_kar} با مبلغ {mablagh_kar} ثبت شد.')
        
        # ذخیره اطلاعات در لیست به صورت دیکشنری
        # Store info in the list as a dictionary
        tamam_hazine_karbar.append({'name': name_kar, 'amount': mablagh_kar})

    elif vorodi_karbar == 2:
        print('\n--- لیست هزینه‌های شما ---')
        # متغیر برای محاسبه جمع کل
        # total: Variable to store the sum of all expenses
        total = 0 
        
        if not tamam_hazine_karbar:
            print("هیچ هزینه‌ای ثبت نشده است.")
        else:
            for item in tamam_hazine_karbar:
                print(f"نام: {item['name']} | مبلغ: {item['amount']}")
                # جمع کردن مبلغ هر آیتم در متغیر total
                # Adding each item's amount to the total variable
                total += item['amount']
            
            print('--------------------')
            print(f'💰 جمع کل هزینه‌ها: {total}')

    elif vorodi_karbar == 3:
        # خروج از برنامه
        # Break the loop to exit the program
        print("خداحافظ!")
        break

    else:
        # نمایش پیام خطا در صورت انتخاب نادرست
        # Error message for invalid input
        print("لطفاً گزینه صحیح را انتخاب کنید {1، 2 یا 3}")
