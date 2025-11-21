# imports
from flask import Flask, jsonify, request
from datetime import datetime


# app venv - -  - - >
app = Flask(__name__)


# test hello
@app.route("/")
def hello():
    return "hello from the main server"
# ------------------------- -----------------------  ---------------------


# dummy vars
COUPONS = [

    {
        "code": "WELCOME100",
        "description": "Flat ₹100 off for new users",
        "discountType": "FLAT",
        "discountValue": 100,
        "maxDiscountAmount": 100,
        "startDate": "2025-01-01",
        "endDate": "2025-12-31",

        "userRules": {
            "eligibleTiers": ["GOLD", "SILVER", "BRONZE"],
            "minLifetimeSpend": 0,
            "minOrders": 0,
            "firstOrderOnly": True,
            "allowedCountries": ["IN", "US"]
        },

        "cartRules": {
            "minCartValue": 300,
            "applicableCategories": ["electronics", "groceries", "fashion"],
            "excludedCategories": [],
            "minItems": 1
        },

        "usageLimitPerUser": 1
    },


    {
        "code": "SAVE20",
        "description": "20% off on electronics",
        "discountType": "PERCENT",
        "discountValue": 20,
        "maxDiscountAmount": 300,
        "startDate": "2025-02-01",
        "endDate": "2025-06-30",

        "userRules": {
            "eligibleTiers": ["GOLD", "SILVER"],
            "minLifetimeSpend": 1000,
            "minOrders": 2,
            "firstOrderOnly": False,
            "allowedCountries": ["IN"]
        },

        "cartRules": {
            "minCartValue": 500,
            "applicableCategories": ["electronics"],
            "excludedCategories": ["gold"],
            "minItems": 1
        },

        "usageLimitPerUser": 3
    },


    {
        "code": "SUPER50",
        "description": "50% off but capped at ₹200",
        "discountType": "PERCENT",
        "discountValue": 50,
        "maxDiscountAmount": 200,
        "startDate": "2025-01-15",
        "endDate": "2025-04-15",

        "userRules": {
            "eligibleTiers": ["GOLD"],
            "minLifetimeSpend": 5000,
            "minOrders": 5,
            "firstOrderOnly": False,
            "allowedCountries": ["IN", "UK"]
        },

        "cartRules": {
            "minCartValue": 1000,
            "applicableCategories": ["fashion", "sports"],
            "excludedCategories": ["gold"],
            "minItems": 2
        },

        "usageLimitPerUser": 2
    }]



# add form and all other factors of validation logic
@app.route('/read_form', methods=['POST'])
def read_form():
    data = request.get_json()
    return  jsonify({"received data" : data})




# ----------------------   helper functions ( validation, discount, best coupons) ---------------------------


def check_coupon_dates(coupon):
    today = datetime.now().date()
    start_date = datetime.strptime(coupon["startDate"], "%Y-%m-%d").date()
    end_date = datetime.strptime(coupon["endDate"], "%Y-%m-%d").date()
    return start_date <= today <= end_date


# check for user rules
def user_rules(coupon, user):

    rules = coupon['userRules']

    # check for tiers
    if user.get('tier') not in rules.get("eligibleTiers", []):
        return False

    # lifetime spend
    if user.get('lifetimeSpend', 0) < rules.get("minLifetimeSpend", 0):
        return False

    # min orders
    if user.get('orders', 0) < rules.get('minOrders', 0):
        return False

    # first order only
    if rules.get('firstOrderOnly', False) and user.get('orders', 0) > 0:
        return False

    # allowed countries
    if user.get('country') not in rules.get("allowedCountries", []):
        return False

    return True



# cart rules
def validate_cart_rules(coupon, cart):

    rules = coupon['cartRules']

    # minCartValue check
    if cart.get('cartValue', 0) < rules.get('minCartValue', 0):
        return False

    # min items
    if cart.get('items', 0) < rules.get('minItems'):
        return False

    cart_categories = set(cart.get("categories", []))
    applicable = set(rules.get("applicableCategories", []))
    excluded = set(rules.get("excludedCategories", []))

    if applicable:
        if cart_categories.isdisjoint(applicable):
            return False

    if excluded:
        if not cart_categories.isdisjoint(excluded):
            return False

    return True



# usage limit per user
def usage_limit(coupon, user):
    rules = coupon['usageLimitPerUser']
    user_used_count = user.get('couponsUsed', {}).get(coupon['code'], 0)
    if user_used_count >= rules:
        return False

    return True



# calculate discount
def calculate_discount(coupon, cart_value):
    if coupon["discountType"] == "FLAT":
        return min(coupon["discountValue"], coupon["maxDiscountAmount"])
    
    elif coupon["discountType"] == "PERCENT":
        percent_value = (cart_value * coupon["discountValue"]) / 100
        return min(percent_value, coupon["maxDiscountAmount"])
    
    return 0


# select best coupon
def pick_best_coupon(coupons, user, cart):

    valid_discount = []

    for coupon in coupons:

        if not check_coupon_dates(coupon):
            continue

        if not user_rules(coupon, user):
           continue

        if not validate_cart_rules(coupon, cart):
            continue

        if not usage_limit(coupon,user):
            continue

        discount = calculate_discount(coupon, cart["cartValue"])

        valid_discount.append({
            "coupon": coupon['code'],
            "discount": discount
        })

    if not valid_discount:
        return {"message": "No valid coupons"}

    best =  max(valid_discount, key=lambda x: x["discount"])
    return best




# apply coupon
@app.route('/apply', methods=['POST'])
def apply_coupon():
    data = request.get_json()

    user = data.get("user", {})
    cart = data.get("cart", {})

    return  jsonify({
        "success": True,
        "bestCoupon": pick_best_coupon( COUPONS, user, cart)
    })




# main server run
if __name__ == '__main__':
    app.run(port=5001)