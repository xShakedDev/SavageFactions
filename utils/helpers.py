import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import calendar
import locale

# הגדרת שפה לעברית
try:
    locale.setlocale(locale.LC_TIME, 'he_IL.UTF-8')
except:
    try:
        locale.setlocale(locale.LC_TIME, 'Hebrew_Israel.1255')
    except:
        pass

def format_hebrew_date(date):
    """
    עיצוב תאריך בעברית
    """
    if isinstance(date, str):
        date = pd.to_datetime(date)
    
    days = ['שני', 'שלישי', 'רביעי', 'חמישי', 'שישי', 'שבת', 'ראשון']
    months = ['ינואר', 'פברואר', 'מרץ', 'אפריל', 'מאי', 'יוני',
              'יולי', 'אוגוסט', 'ספטמבר', 'אוקטובר', 'נובמבר', 'דצמבר']
    
    day_name = days[date.weekday()]
    month_name = months[date.month - 1]
    
    return f"{day_name}, {date.day} ב{month_name} {date.year}"

def calculate_seasonality_factor(date):
    """
    חישוב גורם עונתיות
    """
    month = date.month
    
    # גורמי עונתיות לפי חודשים (ישראל)
    seasonality_factors = {
        1: 0.8,   # ינואר - חורף
        2: 0.7,   # פברואר - חורף
        3: 0.9,   # מרץ - אביב
        4: 1.1,   # אפריל - אביב
        5: 1.2,   # מאי - אביב
        6: 1.3,   # יוני - קיץ
        7: 1.4,   # יולי - קיץ
        8: 1.3,   # אוגוסט - קיץ
        9: 1.1,   # ספטמבר - סתיו
        10: 1.0,  # אוקטובר - סתיו
        11: 0.9,  # נובמבר - סתיו
        12: 0.8   # דצמבר - חורף
    }
    
    return seasonality_factors.get(month, 1.0)

def calculate_weekday_factor(weekday):
    """
    חישוב גורם ימי השבוע
    """
    # גורמי ימי השבוע (ישראל)
    weekday_factors = {
        0: 1.2,  # שני
        1: 1.1,  # שלישי
        2: 1.0,  # רביעי
        3: 1.1,  # חמישי
        4: 1.3,  # שישי
        5: 0.6,  # שבת
        6: 0.8   # ראשון
    }
    
    return weekday_factors.get(weekday, 1.0)

def detect_anomalies(data, threshold=2.0):
    """
    זיהוי חריגים בנתונים
    """
    mean = np.mean(data)
    std = np.std(data)
    
    anomalies = []
    for i, value in enumerate(data):
        z_score = abs((value - mean) / std)
        if z_score > threshold:
            anomalies.append({
                'index': i,
                'value': value,
                'z_score': z_score
            })
    
    return anomalies

def calculate_trend(data, window=7):
    """
    חישוב מגמה בנתונים
    """
    if len(data) < window:
        return 0
    
    # חישוב ממוצע נע
    moving_avg = pd.Series(data).rolling(window=window).mean()
    
    # חישוב שיפוע המגמה
    if len(moving_avg.dropna()) > 1:
        x = np.arange(len(moving_avg.dropna()))
        y = moving_avg.dropna().values
        slope = np.polyfit(x, y, 1)[0]
        return slope
    
    return 0

def optimize_inventory_levels(demand_forecast, lead_time=1, service_level=0.95):
    """
    אופטימיזציה של רמות מלאי
    """
    # חישוב מלאי ביטחון
    demand_std = np.std([f['תחזית_ביקוש'] for f in demand_forecast])
    safety_stock = demand_std * np.sqrt(lead_time) * 1.96  # 95% רמת שירות
    
    # חישוב מלאי מחזור
    avg_demand = np.mean([f['תחזית_ביקוש'] for f in demand_forecast])
    cycle_stock = avg_demand * lead_time / 2
    
    # מלאי כולל
    total_inventory = safety_stock + cycle_stock
    
    return {
        'מלאי_ביטחון': safety_stock,
        'מלאי_מחזור': cycle_stock,
        'מלאי_כולל': total_inventory,
        'רמת_שירות': service_level
    }

def calculate_roi(cost, revenue):
    """
    חישוב החזר השקעה
    """
    if cost == 0:
        return 0
    
    return ((revenue - cost) / cost) * 100

def generate_report_summary(data_summary, predictions, recommendations):
    """
    יצירת סיכום דוח
    """
    report = {
        'תאריך_יצירה': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'סיכום_נתונים': data_summary,
        'תחזיות': predictions,
        'המלצות': recommendations,
        'סטטיסטיקות_כלליות': {
            'מספר_ירקות': len(data_summary.get('סוגי_ירקות', {}).get('רשימה', [])),
            'תקופת_ניתוח': data_summary.get('תקופת_נתונים', {}).get('מספר_ימים', 0),
            'רווח_כולל': data_summary.get('רווחיות', {}).get('סה"כ_רווח', 0)
        }
    }
    
    return report

def validate_data_quality(df, required_columns):
    """
    בדיקת איכות נתונים
    """
    issues = []
    
    # בדיקת עמודות נדרשות
    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        issues.append(f"חסרות עמודות: {missing_columns}")
    
    # בדיקת ערכים חסרים
    for col in required_columns:
        if col in df.columns:
            missing_count = df[col].isnull().sum()
            if missing_count > 0:
                issues.append(f"ערכים חסרים בעמודה {col}: {missing_count}")
    
    # בדיקת ערכים שליליים
    numeric_columns = ['כמות_מוזמנת', 'כמות_נמכרה', 'מחיר_יחידה', 'מחיר_מכירה']
    for col in numeric_columns:
        if col in df.columns:
            negative_count = (df[col] < 0).sum()
            if negative_count > 0:
                issues.append(f"ערכים שליליים בעמודה {col}: {negative_count}")
    
    return issues

def calculate_performance_metrics(actual, predicted):
    """
    חישוב מדדי ביצוע
    """
    if len(actual) != len(predicted):
        return None
    
    # חישוב שגיאות
    mae = np.mean(np.abs(np.array(actual) - np.array(predicted)))
    mse = np.mean((np.array(actual) - np.array(predicted)) ** 2)
    rmse = np.sqrt(mse)
    
    # חישוב R-squared
    ss_res = np.sum((np.array(actual) - np.array(predicted)) ** 2)
    ss_tot = np.sum((np.array(actual) - np.mean(actual)) ** 2)
    r2 = 1 - (ss_res / ss_tot) if ss_tot != 0 else 0
    
    # חישוב MAPE
    mape = np.mean(np.abs((np.array(actual) - np.array(predicted)) / np.array(actual))) * 100
    
    return {
        'MAE': mae,
        'MSE': mse,
        'RMSE': rmse,
        'R2': r2,
        'MAPE': mape
    }

def format_currency(amount):
    """
    עיצוב סכום כסף
    """
    return f"₪{amount:,.2f}"

def get_vegetable_category(vegetable_name):
    """
    קטגוריזציה של ירקות
    """
    categories = {
        'ירקות_עלים': ['חסה', 'כרוב', 'תרד', 'בזיליקום', 'פטרוזיליה', 'שמיר'],
        'ירקות_שורש': ['גזר', 'בטטה', 'סלק', 'צנון', 'שורש_סלרי'],
        'ירקות_פרי': ['עגבניה', 'מלפפון', 'חציל', 'פלפל', 'קישוא', 'דלעת'],
        'ירקות_בצל': ['בצל', 'שום', 'כרישה', 'בצל_ירוק'],
        'ירקות_קטניות': ['אפונה', 'שעועית', 'עדשים', 'חומוס'],
        'תפוחי_אדמה': ['תפוח_אדמה', 'בטטה']
    }
    
    for category, vegetables in categories.items():
        if vegetable_name in vegetables:
            return category
    
    return 'אחר'

def calculate_sustainability_score(vegetable_name, local_sourcing=True, seasonal=True):
    """
    חישוב ציון קיימות
    """
    base_score = 50
    
    # בונוס לירקות מקומיות
    if local_sourcing:
        base_score += 20
    
    # בונוס לירקות עונתיות
    if seasonal:
        base_score += 15
    
    # בונוס לפי סוג ירק
    category = get_vegetable_category(vegetable_name)
    category_bonus = {
        'ירקות_עלים': 10,
        'ירקות_שורש': 15,
        'ירקות_פרי': 5,
        'ירקות_בצל': 12,
        'ירקות_קטניות': 20,
        'תפוחי_אדמה': 8
    }
    
    base_score += category_bonus.get(category, 0)
    
    return min(100, base_score)