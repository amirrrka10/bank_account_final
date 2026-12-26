class BankAccount:


    # ---------- فاز ۱ و ۲ و ۴: سازنده ----------
    def __init__(self, owner, balance):
        self.owner = owner
        self._history = []
        self.is_active = True


        self.balance = balance

    # ---------- فاز ۱: موجودی با property ----------
    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):

        if not self.is_active:
            raise ValueError("حساب مسدود است")
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        self._balance = value

    # ---------- فاز ۱ و ۲: واریز و برداشت ----------
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ واریز باید بیشتر از صفر باشد")
        self.balance = self.balance + amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید بیشتر از صفر باشد")
        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")
        self.balance = self.balance - amount
        self._history.append(f"Withdraw: {amount}")

    # ---------- فاز ۲: تاریخچه ----------
    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    # ---------- فاز ۳: نمایش ----------
    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance})"

    # ---------- فاز ۳: مقایسه (بر اساس موجودی) ----------
    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance

    # ---------- فاز ۳: جمع ----------
    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        new_owner = f"{self.owner} & {other.owner}"
        new_balance = self.balance + other.balance
        return BankAccount(new_owner, new_balance)

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    # ---------- فاز ۴: وضعیت حساب ----------
    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        if not self.is_active:
            return False
        if self.balance == 0:
            return False
        return True


# ---------- سناریوهای تست ----------
def main():
    # ۱. ساخت حساب و نمایش اطلاعات
    print("--- ۱. ساخت حساب ---")
    account = BankAccount("Ali", 5000)
    print(account)
    print(repr(account))

    # ۲. عملیات و تاریخچه
    print("\n--- ۲. واریز، برداشت و تاریخچه ---")
    account.deposit(2000)
    account.withdraw(1000)
    print("تاریخچه:", account.history)
    print("تعداد تراکنش‌ها:", len(account))
    print("اولین تراکنش:", account[0])
    print("دومین تراکنش:", account[1])

    # ۳. اعتبارسنجی موجودی
    print("\n--- ۳. موجودی منفی ---")
    try:
        account.balance = -500
    except ValueError as error:
        print("خطا:", error)

    # ۴. حساب دوم
    print("\n--- ۴. حساب دوم ---")
    acc2 = BankAccount("Reza", 3000)
    print(acc2)

    # ۵. مقایسه
    print("\n--- ۵. مقایسه ---")
    print("account == acc2:", account == acc2)
    print("account > acc2:", account > acc2)

    # ۶. جمع
    print("\n--- ۶. جمع دو حساب ---")
    acc3 = account + acc2
    print(acc3)

    # += هم تست می‌شود
    acc2 += 1000
    print("بعد از += 1000:", acc2)

    # ۷. غیرفعال کردن حساب
    print("\n--- ۷. غیرفعال کردن حساب ---")
    account.close_account()
    try:
        account.deposit(500)
    except ValueError as error:
        print("خطا:", error)

    # ۸. تبدیل نوع و وضعیت منطقی
    print("\n--- ۸. تبدیل نوع و وضعیت منطقی ---")
    print(float(account))

    if account:
        print("حساب فعال است و موجودی دارد.")
    elif not account.is_active:
        print("حساب غیرفعال است.")
    else:
        print("حساب موجودی ندارد.")


if __name__ == "__main__":
    main()