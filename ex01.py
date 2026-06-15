import logging
import re

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    pass


class InsufficientBalanceError(Exception):
    pass


class InvalidPhoneError(Exception):
    pass


def menu():
    print('''
========== VÍ MOMO GIẢ LẬP ==========

1. Nạp tiền vào ví

2. Chuyển tiền

3. Xem số dư hiện tại

4. Xem lịch sử giao dịch

5. Thoát chương trình

=====================================
''')


def deposit(balance):
    try:
        amount = int(
            input("Nhập số tiền cần nạp: ")
        )

        if amount <= 0:
            raise InvalidAmountError

        balance += amount

        print(
            f"\nNạp tiền thành công."
        )

        print(
            f"Số dư hiện tại: "
            f"{balance:,} VND"
        )

        logging.info(
            f"Deposit successful: "
            f"+{amount} VND. "
            f"Current Balance: "
            f"{balance}"
        )

    except ValueError:
        print(
            "Lỗi: Vui lòng nhập số."
        )

        logging.error(
            "ValueError: "
            "Invalid numeric input "
            "for deposit."
        )

    except InvalidAmountError:
        print(
            "Lỗi: Số tiền giao dịch "
            "phải lớn hơn 0."
        )

        logging.error(
            f"InvalidAmountError: "
            f"Attempted to process "
            f"{amount} VND."
        )

    return balance


def transfer(balance):

    print("\n--- CHUYỂN TIỀN ---")

    try:
        phone = input(
            "Nhập số điện thoại "
            "người nhận: "
        )

        if not re.fullmatch(
            r"\d{10}",
            phone
        ):
            raise InvalidPhoneError

        amount = int(
            input(
                "Nhập số tiền cần chuyển: "
            )
        )

        if amount <= 0:
            raise InvalidAmountError

        if amount > balance:
            raise InsufficientBalanceError

        if amount >= 10000000:
            logging.warning(
                f"High value transaction "
                f"detected: {amount} VND "
                f"to {phone}"
            )

        balance -= amount

        print(
            f"\nChuyển tiền thành công "
            f"tới số điện thoại "
            f"{phone}."
        )

        print(
            f"Số tiền đã chuyển: "
            f"{amount:,} VND"
        )

        print(
            f"Số dư còn lại: "
            f"{balance:,} VND"
        )

        logging.info(
            f"Transfer successful: "
            f"-{amount} VND to "
            f"{phone}. "
            f"Current Balance: "
            f"{balance}"
        )

    except ValueError:
        print(
            "Lỗi: Vui lòng nhập số."
        )

        logging.error(
            "ValueError: "
            "Invalid numeric input "
            "for transfer."
        )

    except InvalidPhoneError:
        print(
            "Lỗi: Số điện thoại "
            "không hợp lệ."
        )

        logging.error(
            f"InvalidPhoneError: "
            f"{phone}"
        )

    except InvalidAmountError:
        print(
            "Lỗi: Số tiền giao dịch "
            "phải lớn hơn 0."
        )

        logging.error(
            f"InvalidAmountError: "
            f"Attempted to process "
            f"{amount} VND."
        )

    except InsufficientBalanceError:

        print(
            "\nGiao dịch thất bại: "
            "Số dư của bạn không đủ."
        )

        print(
            f"Số dư hiện tại: "
            f"{balance:,} VND"
        )

        logging.error(
            f"InsufficientBalanceError: "
            f"Attempted to transfer "
            f"{amount} VND with "
            f"balance {balance} VND."
        )

    return balance


def view_balance(balance):

    print(
        "\n--- SỐ DƯ VÍ MOMO ---"
    )

    print(
        f"Số dư hiện tại: "
        f"{balance:,} VND"
    )

    logging.info(
        f"Balance checked. "
        f"Current Balance: "
        f"{balance}"
    )


def view_history():

    try:
        with open(
            "momo_transactions.log",
            "r",
            encoding="utf8"
        ) as file:

            content = file.read()

            if content.strip() == "":
                print(
                    "Chưa có lịch sử "
                    "giao dịch nào "
                    "trong hệ thống."
                )
            else:
                print(
                    "\n--- LỊCH SỬ "
                    "GIAO DỊCH ---"
                )

                print(content)

    except FileNotFoundError:

        print(
            "Chưa có lịch sử "
            "giao dịch nào "
            "trong hệ thống."
        )


def main():

    balance = 0

    while True:

        menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        match choice:

            case "1":
                balance = deposit(
                    balance
                )

            case "2":
                balance = transfer(
                    balance
                )

            case "3":
                view_balance(
                    balance
                )

            case "4":
                view_history()

            case "5":

                logging.info(
                    "System shutdown"
                )

                print(
                    "Cảm ơn bạn đã sử dụng "
                    "dịch vụ."
                )

                break

            case _:
                print(
                    "Lựa chọn "
                    "không hợp lệ."
                )


main()