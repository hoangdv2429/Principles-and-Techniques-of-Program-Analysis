"""Tạo một đầu vào mới để thử bộ kiểm chứng V1.0 (Thuỳ Anh, 20/12/2026).

Dự án nhỏ "phí giao hàng": mã nguồn, kịch bản Gherkin và 3 mutant.
Script tự tính SHA-256 của tệp mã nguồn trên chính máy chạy, nên không lệch xuống dòng.
Chạy từ gốc repo:  python3 tao_dau_vao.py
Tạo: thu_moi/project/ và thu_moi/tests/
"""
import hashlib, json
from pathlib import Path

goc = Path("thu_moi")
src = goc / "project/src/shipping.py"
steps = goc / "tests/steps/shipping_steps.py"
feature = goc / "tests/shipping.feature"
for p in (src, steps, feature):
    p.parent.mkdir(parents=True, exist_ok=True)

src.write_bytes(b'''"""Shipping fee in thousand VND, used only to try the review tool."""


def shipping_fee(weight_kg: int, express: bool) -> int:
    if weight_kg <= 0:
        raise ValueError("weight must be positive")
    if weight_kg <= 2:
        fee = 20
    else:
        fee = 20 + 5 * (weight_kg - 2)
    if express:
        fee = fee * 2
    return fee
''')

feature.write_bytes(b'''Feature: Shipping fee
  Scenario Outline: Fee by weight and service
    Given a parcel of <weight> kg
    And the service is <service>
    Then the fee should be <fee>

    Examples:
      | weight | service  | fee |
      | 1      | standard | 20  |
      | 5      | standard | 35  |
      | 3      | express  | 50  |
''')

steps.write_bytes(b'''from behave import given, then
from shipping import shipping_fee


@given("a parcel of {weight:d} kg")
def parcel(context, weight):
    context.weight = weight


@given("the service is {service}")
def service(context, service):
    context.express = service == "express"


@then("the fee should be {fee:d}")
def fee(context, fee):
    assert shipping_fee(context.weight, context.express) == fee
''')

h = hashlib.sha256(src.read_bytes()).hexdigest()
mutants = [
    ("boundary-2kg", "weight_kg <= 2", "weight_kg < 2"),
    ("rate-per-kg", "5 * (weight_kg - 2)", "4 * (weight_kg - 2)"),
    ("express-double", "fee * 2", "fee + 2"),
]
(goc / "project/mutants.json").write_text(json.dumps({
    "schema": "behave-local-mutants/1",
    "mutants": [{"id": i, "path": "shipping.py", "sha256": h, "before": b, "after": a}
                for i, b, a in mutants]}, indent=2) + "\n", encoding="utf-8")
print("Đã tạo thu_moi/ (3 mutant), sha256 =", h[:12])
