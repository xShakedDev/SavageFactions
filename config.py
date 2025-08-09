"""
קובץ הגדרות למערכת הזמנות ירקות
"""

# הגדרות כלליות
SYSTEM_NAME = "מערכת הזמנות ירקות עם בינה מלאכותית"
VERSION = "1.0.0"

# הגדרות מודל בינה מלאכותית
AI_CONFIG = {
    'random_forest_n_estimators': 100,
    'random_forest_random_state': 42,
    'test_size': 0.2,
    'confidence_level': 0.95,
    'safety_stock_multiplier': 1.96
}

# הגדרות עיבוד נתונים
DATA_CONFIG = {
    'date_format': '%Y-%m-%d',
    'encoding': 'utf-8-sig',
    'decimal_separator': '.',
    'thousands_separator': ','
}

# הגדרות תחזית
FORECAST_CONFIG = {
    'max_days_ahead': 30,
    'default_days_ahead': 7,
    'min_data_points': 10,
    'seasonality_period': 7
}

# הגדרות מלאי
INVENTORY_CONFIG = {
    'default_lead_time': 1,
    'default_service_level': 0.95,
    'min_safety_stock': 5,
    'max_safety_stock': 100
}

# הגדרות ירקות
VEGETABLES_CONFIG = {
    'categories': {
        'ירקות_עלים': ['חסה', 'כרוב', 'תרד', 'בזיליקום', 'פטרוזיליה', 'שמיר'],
        'ירקות_שורש': ['גזר', 'בטטה', 'סלק', 'צנון', 'שורש_סלרי'],
        'ירקות_פרי': ['עגבניה', 'מלפפון', 'חציל', 'פלפל', 'קישוא', 'דלעת'],
        'ירקות_בצל': ['בצל', 'שום', 'כרישה', 'בצל_ירוק'],
        'ירקות_קטניות': ['אפונה', 'שעועית', 'עדשים', 'חומוס'],
        'תפוחי_אדמה': ['תפוח_אדמה', 'בטטה']
    },
    'shelf_life_days': {
        'חסה': 7,
        'עגבניה': 14,
        'מלפפון': 10,
        'גזר': 21,
        'בצל': 30,
        'תפוח_אדמה': 60,
        'פלפל': 14,
        'חציל': 10
    }
}

# הגדרות עונתיות (ישראל)
SEASONALITY_CONFIG = {
    'spring_months': [3, 4, 5],
    'summer_months': [6, 7, 8],
    'autumn_months': [9, 10, 11],
    'winter_months': [12, 1, 2],
    'seasonal_factors': {
        'spring': 1.1,
        'summer': 1.3,
        'autumn': 1.0,
        'winter': 0.8
    }
}

# הגדרות ימי השבוע (ישראל)
WEEKDAY_CONFIG = {
    'weekend_days': [5, 6],  # שישי, שבת
    'weekday_factors': {
        0: 1.2,  # שני
        1: 1.1,  # שלישי
        2: 1.0,  # רביעי
        3: 1.1,  # חמישי
        4: 1.3,  # שישי
        5: 0.6,  # שבת
        6: 0.8   # ראשון
    }
}

# הגדרות קבצים
FILE_CONFIG = {
    'models_path': 'models/',
    'data_path': 'data/',
    'reports_path': 'reports/',
    'supported_formats': ['.csv', '.xlsx', '.xls'],
    'encoding': 'utf-8-sig'
}

# הגדרות ממשק משתמש
UI_CONFIG = {
    'page_title': "מערכת הזמנות ירקות עם בינה מלאכותית",
    'page_icon': "🥬",
    'layout': "wide",
    'theme': {
        'primary_color': "#2E8B57",
        'secondary_color': "#228B22",
        'background_color': "#f0f8f0",
        'text_color': "#333333"
    }
}

# הגדרות התראות
ALERT_CONFIG = {
    'low_stock_threshold': 0.1,  # 10% מהמלאי הרגיל
    'high_demand_threshold': 1.5,  # 150% מהביקוש הממוצע
    'price_change_threshold': 0.2,  # 20% שינוי במחיר
    'anomaly_threshold': 2.0  # Z-score לזיהוי חריגים
}

# הגדרות ביצועים
PERFORMANCE_CONFIG = {
    'cache_models': True,
    'cache_data': True,
    'max_data_points': 10000,
    'batch_size': 1000,
    'parallel_processing': True
}