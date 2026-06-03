atm_vault_balance = 50000000
user_account_balance = 10000000

def display_balances():
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")

def deposit_money(amount):
    global user_account_balance, atm_vault_balance
    
    if amount <= 0:
        print("Số tiền không hợp lệ")
        return False
        
    user_account_balance += amount
    atm_vault_balance += amount
    
    print("Giao dịch thành công! Số dư tài khoản hiện tại:", f"{user_account_balance:,} VND.")
    return True

def check_withdrawal_rules(amount):
    if amount <= 0:
        return "INVALID_AMOUNT"
        
    if amount % 50000 != 0:
        return "INVALID_MULTIPLE"
        
    fee = 1100
    total_deduction = amount + fee
    
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
        
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
        
    return "OK"

def execute_withdrawal(total_deduction, amount_to_dispense):
    global user_account_balance, atm_vault_balance
    
    fee = total_deduction - amount_to_dispense
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense
    
    print("Giao dịch đang xử lý...")
    print(f"Phí giao dịch: {fee:,} VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")

def main():
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")
        
        choice = input("Vui lòng chọn giao dịch (1-4): ").strip()
        
        if choice == "1":
            display_balances()
            
        elif choice == "2":
            print("--- NẠP TIỀN ---")
            try:
                amount = int(input("Nhập số tiền muốn nạp: "))
                deposit_money(amount)
            except ValueError:
                print("Số tiền không hợp lệ")
                
        elif choice == "3":
            print("--- RÚT TIỀN ---")
            try:
                amount = int(input("Nhập số tiền cần rút: "))
                
                status = check_withdrawal_rules(amount)
                
                if status == "INVALID_AMOUNT":
                    print("Số tiền không hợp lệ")
                elif status == "INVALID_MULTIPLE":
                    print("Số tiền rút phải là bội số của 50,000")
                elif status == "INSUFFICIENT_FUNDS":
                    print("Giao dịch thất bại: Tài khoản không đủ số dư (Cần thêm chi phí giao dịch 1,100 VND).")
                elif status == "ATM_OUT_OF_CASH":
                    print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                elif status == "OK":
                    fee = 1100
                    total_deduction = amount + fee
                    execute_withdrawal(total_deduction, amount)
            except ValueError:
                print("Số tiền không hợp lệ")
                
        elif choice == "4":
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break
        else:
            print("Lỗi: Chức năng không hợp lệ. Vui lòng chọn lại từ 1 đến 4.")

if __name__ == "__main__":
    main()