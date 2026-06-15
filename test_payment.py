import unittest

from main import (
    InvalidAmountError
)


def calculate_balance(
    current_balance,
    transfer_amount
):

    if transfer_amount <= 0:
        raise InvalidAmountError

    return (
        current_balance
        - transfer_amount
    )


class TestMoMo(unittest.TestCase):

    def test_transfer_success(self):

        result = calculate_balance(
            500000,
            200000
        )

        self.assertEqual(
            result,
            300000
        )

    def test_transfer_full_balance(self):

        result = calculate_balance(
            500000,
            500000
        )

        self.assertEqual(
            result,
            0
        )

    def test_invalid_amount(self):

        with self.assertRaises(
            InvalidAmountError
        ):
            calculate_balance(
                500000,
                -1000
            )


if __name__ == "__main__":
    unittest.main()