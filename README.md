
---

# **Coupon Engine — Rule-Based Discount System (Flask)**

A fully functional **coupon engine** built using **Python + Flask**, designed to validate and apply the best possible discount based on user data, cart details, coupon rules, and usage limits.

This project simulates how real e-commerce platforms process coupon logic behind the scenes.

---

## 🚀 **Features**

### ✅ **Date Validation**

Ensures coupons can only be applied within their active date range.

### ✅ **User-Based Rules**

Checks:

* Eligible user tier
* Lifetime spend
* Minimum orders
* First-order-only coupons
* Allowed countries

### ✅ **Cart-Based Rules**

Validates:

* Minimum cart value
* Category match
* Excluded categories
* Minimum items required

### ✅ **Usage Limits**

Prevents users from applying coupons more times than allowed.

### ✅ **Best Coupon Selection**

When multiple coupons are valid, the system automatically picks the one offering the **highest discount**.

---

## 🧠 **How It Works**

1. The user sends:

   * `user` data (tier, country, orders, spend, usage history)
   * `cart` data (value, items, categories)
2. The backend checks:

   * Coupon date → valid?
   * User rules → pass/fail
   * Cart rules → pass/fail
   * Usage limit → exceeded or not?
3. All valid coupons are compared.
4. Response returns the **best coupon + discount amount**.

---

## 📡 **API Endpoint**

### **POST /apply**

**Request Body:**

```json
{
  "user": {
    "tier": "GOLD",
    "country": "IN",
    "lifetimeSpend": 2000,
    "orders": 3,
    "couponsUsed": {}
  },
  "cart": {
    "cartValue": 900,
    "items": 3,
    "categories": ["electronics"]
  }
}
```

**Successful Response:**

```json
{
  "coupon": "SAVE20",
  "discount": 180
}
```

If no coupon matches:

```json
{
  "message": "No valid coupons"
}
```

---

## 🛠️ **Tech Stack**

* **Python**
* **Flask**
* **Postman** (for testing)
* No database required — uses in-memory coupon configuration

---

## ▶️ **Run Locally**

Clone the repo and run:

```bash
python main.py
```

Server runs on:

```
http://127.0.0.1:5001
```

Test using Postman or any API client.

---

## 📌 **Project Goals**

This project focuses on **backend logic**, not UI.
The main aim is to demonstrate real-world rule engines used in e-commerce platforms.

---

## 📃**Results**
<img width="541" height="618" alt="Screenshot 2025-11-22 024445" src="https://github.com/user-attachments/assets/0a61234e-e2a1-4161-a319-257d3377c226" />

