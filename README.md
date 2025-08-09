# 🥬 מערכת הזמנות ירקות עם בינה מלאכותית

מערכת חכמה לחישוב הזמנות ירקות יומיות באמצעות בינה מלאכותית וניתוח נתונים.

## ✨ תכונות עיקריות

- 📊 **ניתוח דוחות הזמנות ומכירות** - טעינה ועיבוד נתונים מ-CSV ו-Excel
- 🤖 **חישוב הזמנות באמצעות AI** - שימוש באלגוריתמי למידת מכונה מתקדמים
- 📈 **תחזיות מכירות מתקדמות** - תחזית ביקוש לימים הבאים
- 📅 **תמיכה בתכנון יומי, שבועי וחודשי** - ניתוח מגמות לאורך זמן
- 🎯 **התאמה אישית לפי סוגי ירקות** - מודלים נפרדים לכל ירק
- 📱 **ממשק משתמש ידידותי** - ממשק Streamlit בעברית
- 💾 **שמירה וטעינה של מודלים** - שמירת מודלים מאומנים לשימוש חוזר

## 🚀 התקנה מהירה

### 1. התקנת Python
וודא שיש לך Python 3.8 או גרסה חדשה יותר מותקן.

### 2. התקנת תלויות
```bash
pip3 install --break-system-packages pandas numpy scikit-learn matplotlib seaborn streamlit plotly openpyxl xlrd
```

### 3. הרצת המערכת
```bash
# הרצה מהירה לבדיקה
python3 run_demo.py

# הפעלת ממשק גרפי
streamlit run app.py
```

## 📁 מבנה הפרויקט

```
vegetable-ordering-system/
├── app.py                 # האפליקציה הראשית (Streamlit)
├── ai_engine.py          # מנוע הבינה המלאכותית
├── data_processor.py     # עיבוד נתונים
├── config.py             # הגדרות מערכת
├── run_demo.py           # סקריפט הרצה מהיר
├── requirements.txt      # תלויות Python
├── README.md            # קובץ זה
├── models/              # מודלים מאומנים
├── data/                # קבצי נתונים לדוגמה
└── utils/               # כלים עזר
    ├── __init__.py
    └── helpers.py
```

## 📊 פורמט קבצי נתונים

### דוח הזמנות (CSV/Excel)
| עמודה | תיאור | דוגמה |
|--------|--------|--------|
| תאריך | תאריך ההזמנה | 2024-01-01 |
| שם_ירק | שם הירק | עגבניה |
| כמות_מוזמנת | כמות שהוזמנה | 150 |
| מחיר_יחידה | מחיר ליחידה | 3.50 |

### דוח מכירות (CSV/Excel)
| עמודה | תיאור | דוגמה |
|--------|--------|--------|
| תאריך | תאריך המכירה | 2024-01-01 |
| שם_ירק | שם הירק | עגבניה |
| כמות_נמכרה | כמות שנמכרה | 135 |
| מחיר_מכירה | מחיר מכירה | 5.20 |

## 🤖 אלגוריתמים

### תחזית ביקוש
- **Random Forest** - אלגוריתם למידת מכונה מתקדם
- **Time Series Analysis** - ניתוח מגמות לאורך זמן
- **Seasonality Detection** - זיהוי דפוסים עונתיים

### אופטימיזציה
- **Safety Stock Calculation** - חישוב מלאי ביטחון
- **Service Level Optimization** - אופטימיזציה לפי רמת שירות
- **Cost-Benefit Analysis** - ניתוח עלות-תועלת

### ניתוח נתונים
- **Anomaly Detection** - זיהוי חריגים
- **Trend Analysis** - ניתוח מגמות
- **Performance Metrics** - מדדי ביצוע

## 🎯 שימוש במערכת

### 1. טעינת נתונים
- העלה קבצי CSV או Excel עם נתוני הזמנות ומכירות
- המערכת תבדוק ותנקה את הנתונים אוטומטית

### 2. אימון מודל
- בחר בין אימון מודל כללי או מודל ספציפי לירק
- צפה במדדי הביצוע של המודל

### 3. יצירת תחזיות
- בחר ירק לתחזית
- הגדר מספר ימים לתחזית
- קבל המלצות הזמנה מפורטות

### 4. ניתוח נתונים
- צפה בסטטיסטיקות כלליות
- ניתוח לפי ירק ספציפי
- גרפים ומגמות

## 📈 דוגמה לשימוש

```python
from ai_engine import VegetableOrderingAI
from data_processor import DataProcessor

# אתחול מערכות
ai_engine = VegetableOrderingAI()
data_processor = DataProcessor()

# טעינת נתונים
data_processor.load_orders_data('orders.csv')
data_processor.load_sales_data('sales.csv')

# אימון מודל
result = ai_engine.train_model(
    data_processor.orders_data, 
    data_processor.sales_data, 
    'עגבניה'
)

# תחזית ביקוש
forecast = ai_engine.predict_demand(
    data_processor.orders_data, 
    data_processor.sales_data, 
    days_ahead=7, 
    vegetable_name='עגבניה'
)

# חישוב הזמנה אופטימלית
optimal_order = ai_engine.calculate_optimal_order(
    data_processor.orders_data, 
    data_processor.sales_data, 
    'עגבניה', 
    days_ahead=7
)

print(f"הזמנה מומלצת: {optimal_order['הזמנה_מומלצת']:.0f} יחידות")
```

## 🔧 הגדרות מתקדמות

המערכת כוללת קובץ `config.py` עם הגדרות מתקדמות:

- **AI_CONFIG** - הגדרות מודל בינה מלאכותית
- **FORECAST_CONFIG** - הגדרות תחזית
- **INVENTORY_CONFIG** - הגדרות מלאי
- **SEASONALITY_CONFIG** - הגדרות עונתיות
- **WEEKDAY_CONFIG** - הגדרות ימי השבוע

## 📊 דוגמאות תוצאות

### תחזית ביקוש
```
🥬 תחזית עבור עגבניה:
   📦 הזמנה מומלצת: 418 יחידות
   📊 ביקוש ממוצע יומי: 58.0 יחידות
   🛡️ מלאי ביטחון: 11.6 יחידות
   📅 תחזית יומית:
      2024-01-04: 50.4 יחידות
      2024-01-05: 69.8 יחידות
      2024-01-06: 58.8 יחידות
```

### ניתוח נתונים
```
📊 סה"כ הזמנות: 24,900
💰 סה"כ מכירות: 22,471
💵 רווח כולל: ₪58,391
📈 דיוק מודל (R²): 0.464
```

## 🛠️ פתרון בעיות

### שגיאת התקנה
```bash
# אם יש בעיה עם התקנה, נסה:
pip3 install --break-system-packages --upgrade pip
pip3 install --break-system-packages -r requirements.txt
```

### שגיאת הרצה
```bash
# וודא שכל התלויות מותקנות
python3 -c "import pandas, streamlit, sklearn; print('OK')"
```

### בעיות עברית
- וודא שהקבצים מוגדרים ב-UTF-8
- השתמש ב-`encoding='utf-8-sig'` לקריאת קבצים

## 📞 תמיכה

לשאלות ותמיכה:
- בדוק את הלוגים בקונסול
- וודא שכל התלויות מותקנות
- בדוק פורמט קבצי הנתונים

## 📄 רישיון

פרויקט זה זמין תחת רישיון MIT.

---

**🥬 פותח עם ❤️ ב-Python עבור ניהול הזמנות ירקות חכם**

