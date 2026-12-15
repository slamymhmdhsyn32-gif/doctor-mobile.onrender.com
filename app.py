from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

# اطلاعات زیر را با مشخصات خودت جایگزین کن
PROFILE = {
    "name": "تیم دکتر موبایل",
    "brand": "دکتر موبایل",
    "phone": "0912 000 0000",
    "eitaa": "MS201090",  # شناسه ایتا بدون @
    "address": "آدرس مغازه یا محدوده فعالیت شما",
    "instagram": "https://instagram.com/",
}

SERVICES = [
    ("smartphone", "تعمیر تخصصی برد", "عیب‌یابی و تعمیر مشکلات پیچیده سخت‌افزاری با دقت بالا."),
    ("monitor", "تعویض ال‌سی‌دی", "تعویض نمایشگر انواع گوشی با قطعات باکیفیت و تست کامل."),
    ("battery-charging", "تعویض باتری", "رفع مشکل زود خالی شدن شارژ و خاموشی ناگهانی گوشی."),
    ("plug", "تعمیر سوکت شارژ", "رفع قطعی شارژ، اتصالی و ایرادهای درگاه شارژ."),
    ("settings", "رفع مشکلات نرم‌افزاری", "رفع هنگ، کندی، مشکلات سیستم‌عامل و راه‌اندازی مجدد."),
    ("droplets", "آب‌خوردگی و نجات اطلاعات", "بررسی تخصصی دستگاه‌های آسیب‌دیده و تلاش برای بازیابی اطلاعات."),
]

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        customer = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        message = request.form.get("message", "").strip()
        if not customer or not phone or not message:
            flash("لطفاً همه فیلدها را کامل کن.", "error")
        else:
            # در نسخه ساده، پیام در ترمینال سرور نمایش داده می‌شود.
            print(f"درخواست جدید | نام: {customer} | تلفن: {phone} | پیام: {message}")
            flash("درخواستت ثبت شد. به‌زودی باهات تماس می‌گیریم.", "success")
            return redirect(url_for("home") + "#contact")

    return render_template("index.html", profile=PROFILE, services=SERVICES)

if __name__ == "__main__":
    app.run(debug=True)
