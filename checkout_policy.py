from dataclasses import dataclass
from decimal import Decimal


class CheckoutPolicyError(ValueError):
    pass


@dataclass(frozen=True)
class CheckoutInput:
    subtotal: Decimal
    freight: Decimal
    coupon_code: str | None
    payment_limit: Decimal


def calculate_total(data: CheckoutInput) -> Decimal:
    """
    Calcula o valor final do pedido sem tocar em gateways, filas ou expedição.

    Regra:
    - Cupom BLACK50 dá 50% de desconto apenas sobre o subtotal.
    - Frete continua sendo cobrado.
    - O pedido só é aceito se o limite de pagamento cobrir o total final.
    """
    _validate_positive_values(data)

    discount = _calculate_discount(data.subtotal, data.coupon_code)
    total = (data.subtotal - discount) + data.freight

    if data.payment_limit <= Decimal("0"):
        raise CheckoutPolicyError("Pagamento não autorizado: limite zerado.")

    if data.payment_limit < total:
        raise CheckoutPolicyError("Saldo/limite insuficiente para concluir o pedido.")

    return total


def _calculate_discount(subtotal: Decimal, coupon_code: str | None) -> Decimal:
    if coupon_code == "BLACK50":
        return subtotal * Decimal("0.50")
    return Decimal("0")


def _validate_positive_values(data: CheckoutInput) -> None:
    if data.subtotal <= 0:
        raise CheckoutPolicyError("Subtotal inválido.")
    if data.freight < 0:
        raise CheckoutPolicyError("Frete inválido.")
    if data.payment_limit < 0:
        raise CheckoutPolicyError("Limite de pagamento inválido.")
