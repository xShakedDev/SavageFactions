import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os
import warnings
warnings.filterwarnings('ignore')

class DataProcessor:
    """
    מערכת עיבוד נתונים להזמנות ומכירות ירקות
    """
    
    def __init__(self):
        self.orders_data = None
        self.sales_data = None
        self.processed_data = None
        
    def load_orders_data(self, file_path):
        """
        טעינת נתוני הזמנות מקובץ CSV או Excel
        """
        try:
            if file_path.endswith('.csv'):
                self.orders_data = pd.read_csv(file_path)
            elif file_path.endswith(('.xlsx', '.xls')):
                self.orders_data = pd.read_excel(file_path)
            else:
                raise ValueError("פורמט קובץ לא נתמך. השתמש ב-CSV או Excel")
            
            # וידוא שיש את העמודות הנדרשות
            required_columns = ['תאריך', 'שם_ירק', 'כמות_מוזמנת', 'מחיר_יחידה']
            missing_columns = [col for col in required_columns if col not in self.orders_data.columns]
            
            if missing_columns:
                raise ValueError(f"חסרות עמודות נדרשות: {missing_columns}")
            
            # ניקוי נתונים
            self.orders_data = self._clean_orders_data(self.orders_data)
            
            return True
            
        except Exception as e:
            print(f"שגיאה בטעינת נתוני הזמנות: {str(e)}")
            return False
    
    def load_sales_data(self, file_path):
        """
        טעינת נתוני מכירות מקובץ CSV או Excel
        """
        try:
            if file_path.endswith('.csv'):
                self.sales_data = pd.read_csv(file_path)
            elif file_path.endswith(('.xlsx', '.xls')):
                self.sales_data = pd.read_excel(file_path)
            else:
                raise ValueError("פורמט קובץ לא נתמך. השתמש ב-CSV או Excel")
            
            # וידוא שיש את העמודות הנדרשות
            required_columns = ['תאריך', 'שם_ירק', 'כמות_נמכרה', 'מחיר_מכירה']
            missing_columns = [col for col in required_columns if col not in self.sales_data.columns]
            
            if missing_columns:
                raise ValueError(f"חסרות עמודות נדרשות: {missing_columns}")
            
            # ניקוי נתונים
            self.sales_data = self._clean_sales_data(self.sales_data)
            
            return True
            
        except Exception as e:
            print(f"שגיאה בטעינת נתוני מכירות: {str(e)}")
            return False
    
    def _clean_orders_data(self, df):
        """
        ניקוי נתוני הזמנות
        """
        # המרת תאריך
        df['תאריך'] = pd.to_datetime(df['תאריך'], errors='coerce')
        
        # הסרת שורות עם תאריכים לא תקינים
        df = df.dropna(subset=['תאריך'])
        
        # וידוא שכמויות חיוביות
        df['כמות_מוזמנת'] = pd.to_numeric(df['כמות_מוזמנת'], errors='coerce')
        df = df[df['כמות_מוזמנת'] > 0]
        
        # וידוא שמחירים חיוביים
        df['מחיר_יחידה'] = pd.to_numeric(df['מחיר_יחידה'], errors='coerce')
        df = df[df['מחיר_יחידה'] > 0]
        
        # ניקוי שמות ירקות
        df['שם_ירק'] = df['שם_ירק'].str.strip()
        df = df[df['שם_ירק'].notna()]
        
        return df
    
    def _clean_sales_data(self, df):
        """
        ניקוי נתוני מכירות
        """
        # המרת תאריך
        df['תאריך'] = pd.to_datetime(df['תאריך'], errors='coerce')
        
        # הסרת שורות עם תאריכים לא תקינים
        df = df.dropna(subset=['תאריך'])
        
        # וידוא שכמויות חיוביות
        df['כמות_נמכרה'] = pd.to_numeric(df['כמות_נמכרה'], errors='coerce')
        df = df[df['כמות_נמכרה'] >= 0]  # מכירות יכולות להיות 0
        
        # וידוא שמחירים חיוביים
        df['מחיר_מכירה'] = pd.to_numeric(df['מחיר_מכירה'], errors='coerce')
        df = df[df['מחיר_מכירה'] > 0]
        
        # ניקוי שמות ירקות
        df['שם_ירק'] = df['שם_ירק'].str.strip()
        df = df[df['שם_ירק'].notna()]
        
        return df
    
    def merge_data(self):
        """
        מיזוג נתוני הזמנות ומכירות
        """
        if self.orders_data is None or self.sales_data is None:
            raise ValueError("יש לטעון קודם נתוני הזמנות ומכירות")
        
        # מיזוג לפי תאריך ושם ירק
        merged_data = pd.merge(
            self.orders_data, 
            self.sales_data, 
            on=['תאריך', 'שם_ירק'], 
            how='outer'
        )
        
        # מילוי ערכים חסרים
        merged_data['כמות_מוזמנת'] = merged_data['כמות_מוזמנת'].fillna(0)
        merged_data['כמות_נמכרה'] = merged_data['כמות_נמכרה'].fillna(0)
        merged_data['מחיר_יחידה'] = merged_data['מחיר_יחידה'].fillna(
            merged_data.groupby('שם_ירק')['מחיר_יחידה'].transform('mean')
        )
        merged_data['מחיר_מכירה'] = merged_data['מחיר_מכירה'].fillna(
            merged_data.groupby('שם_ירק')['מחיר_מכירה'].transform('mean')
        )
        
        # מיון לפי תאריך
        merged_data = merged_data.sort_values(['תאריך', 'שם_ירק'])
        
        self.processed_data = merged_data
        return merged_data
    
    def get_data_summary(self):
        """
        קבלת סיכום נתונים
        """
        if self.processed_data is None:
            self.merge_data()
        
        summary = {
            'תקופת_נתונים': {
                'תאריך_התחלה': self.processed_data['תאריך'].min(),
                'תאריך_סיום': self.processed_data['תאריך'].max(),
                'מספר_ימים': (self.processed_data['תאריך'].max() - self.processed_data['תאריך'].min()).days
            },
            'סוגי_ירקות': {
                'מספר_סוגים': self.processed_data['שם_ירק'].nunique(),
                'רשימה': self.processed_data['שם_ירק'].unique().tolist()
            },
            'סטטיסטיקות_הזמנות': {
                'סה"כ_הזמנות': self.processed_data['כמות_מוזמנת'].sum(),
                'ממוצע_יומי': self.processed_data.groupby('תאריך')['כמות_מוזמנת'].sum().mean(),
                'הזמנה_גבוהה_ביותר': self.processed_data['כמות_מוזמנת'].max()
            },
            'סטטיסטיקות_מכירות': {
                'סה"כ_מכירות': self.processed_data['כמות_נמכרה'].sum(),
                'ממוצע_יומי': self.processed_data.groupby('תאריך')['כמות_נמכרה'].sum().mean(),
                'מכירה_גבוהה_ביותר': self.processed_data['כמות_נמכרה'].max()
            },
            'רווחיות': {
                'סה"כ_רווח': ((self.processed_data['מחיר_מכירה'] - self.processed_data['מחיר_יחידה']) * 
                              self.processed_data['כמות_נמכרה']).sum(),
                'רווח_ממוצע_ליחידה': (self.processed_data['מחיר_מכירה'] - self.processed_data['מחיר_יחידה']).mean()
            }
        }
        
        return summary
    
    def get_vegetable_analysis(self, vegetable_name):
        """
        ניתוח מפורט עבור ירק ספציפי
        """
        if self.processed_data is None:
            self.merge_data()
        
        veg_data = self.processed_data[self.processed_data['שם_ירק'] == vegetable_name].copy()
        
        if veg_data.empty:
            return None
        
        # חישוב מגמות
        veg_data['יום_בשבוע'] = veg_data['תאריך'].dt.dayofweek
        veg_data['חודש'] = veg_data['תאריך'].dt.month
        
        analysis = {
            'ירק': vegetable_name,
            'סטטיסטיקות_כלליות': {
                'מספר_רשומות': len(veg_data),
                'תקופה': f"{veg_data['תאריך'].min().strftime('%Y-%m-%d')} עד {veg_data['תאריך'].max().strftime('%Y-%m-%d')}",
                'סה"כ_הזמנות': veg_data['כמות_מוזמנת'].sum(),
                'סה"כ_מכירות': veg_data['כמות_נמכרה'].sum(),
                'אחוז_מכירה': (veg_data['כמות_נמכרה'].sum() / veg_data['כמות_מוזמנת'].sum() * 100) if veg_data['כמות_מוזמנת'].sum() > 0 else 0
            },
            'מגמות_יומיות': {
                'יום_פופולרי_להזמנות': veg_data.groupby('יום_בשבוע')['כמות_מוזמנת'].sum().idxmax(),
                'יום_פופולרי_למכירות': veg_data.groupby('יום_בשבוע')['כמות_נמכרה'].sum().idxmax(),
                'ממוצע_הזמנות_ליום': veg_data.groupby('יום_בשבוע')['כמות_מוזמנת'].sum().mean(),
                'ממוצע_מכירות_ליום': veg_data.groupby('יום_בשבוע')['כמות_נמכרה'].sum().mean()
            },
            'מגמות_עונתיות': {
                'חודש_פופולרי_להזמנות': veg_data.groupby('חודש')['כמות_מוזמנת'].sum().idxmax(),
                'חודש_פופולרי_למכירות': veg_data.groupby('חודש')['כמות_נמכרה'].sum().idxmax()
            },
            'רווחיות': {
                'רווח_כולל': ((veg_data['מחיר_מכירה'] - veg_data['מחיר_יחידה']) * veg_data['כמות_נמכרה']).sum(),
                'רווח_ממוצע_ליחידה': (veg_data['מחיר_מכירה'] - veg_data['מחיר_יחידה']).mean(),
                'מחיר_מכירה_ממוצע': veg_data['מחיר_מכירה'].mean(),
                'מחיר_הזמנה_ממוצע': veg_data['מחיר_יחידה'].mean()
            }
        }
        
        return analysis
    
    def create_sample_data(self, days=30):
        """
        יצירת נתוני דוגמה לבדיקה
        """
        # יצירת תאריכים
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        dates = pd.date_range(start=start_date, end=end_date, freq='D')
        
        # רשימת ירקות לדוגמה
        vegetables = ['עגבניה', 'מלפפון', 'חסה', 'גזר', 'בצל', 'תפוח_אדמה', 'פלפל', 'חציל']
        
        orders_data = []
        sales_data = []
        
        for date in dates:
            for veg in vegetables:
                # הזמנות - יותר בימי ראשון-חמישי
                if date.weekday() < 5:
                    order_amount = np.random.randint(50, 200)
                else:
                    order_amount = np.random.randint(20, 80)
                
                # מכירות - תלויות בהזמנות + וריאציה
                sales_amount = max(0, int(order_amount * np.random.uniform(0.7, 1.1)))
                
                # מחירים
                base_price = np.random.uniform(2, 8)
                sale_price = base_price * np.random.uniform(1.2, 1.8)
                
                orders_data.append({
                    'תאריך': date,
                    'שם_ירק': veg,
                    'כמות_מוזמנת': order_amount,
                    'מחיר_יחידה': round(base_price, 2)
                })
                
                sales_data.append({
                    'תאריך': date,
                    'שם_ירק': veg,
                    'כמות_נמכרה': sales_amount,
                    'מחיר_מכירה': round(sale_price, 2)
                })
        
        # יצירת DataFrames
        self.orders_data = pd.DataFrame(orders_data)
        self.sales_data = pd.DataFrame(sales_data)
        
        return self.orders_data, self.sales_data
    
    def save_processed_data(self, file_path):
        """
        שמירת נתונים מעובדים
        """
        if self.processed_data is None:
            self.merge_data()
        
        if file_path.endswith('.csv'):
            self.processed_data.to_csv(file_path, index=False, encoding='utf-8-sig')
        elif file_path.endswith('.xlsx'):
            self.processed_data.to_excel(file_path, index=False)
        else:
            raise ValueError("פורמט קובץ לא נתמך. השתמש ב-CSV או Excel")
    
    def get_weekly_analysis(self):
        """
        ניתוח שבועי של הנתונים
        """
        if self.processed_data is None:
            self.merge_data()
        
        # הוספת עמודת שבוע
        self.processed_data['שבוע'] = self.processed_data['תאריך'].dt.isocalendar().week
        self.processed_data['שנה'] = self.processed_data['תאריך'].dt.year
        
        weekly_analysis = self.processed_data.groupby(['שנה', 'שבוע']).agg({
            'כמות_מוזמנת': 'sum',
            'כמות_נמכרה': 'sum',
            'מחיר_יחידה': 'mean',
            'מחיר_מכירה': 'mean'
        }).reset_index()
        
        # חישוב רווח שבועי
        weekly_analysis['רווח_שבועי'] = (
            (weekly_analysis['מחיר_מכירה'] - weekly_analysis['מחיר_יחידה']) * 
            weekly_analysis['כמות_נמכרה']
        )
        
        return weekly_analysis
    
    def get_monthly_analysis(self):
        """
        ניתוח חודשי של הנתונים
        """
        if self.processed_data is None:
            self.merge_data()
        
        # הוספת עמודות חודש ושנה
        self.processed_data['חודש'] = self.processed_data['תאריך'].dt.month
        self.processed_data['שנה'] = self.processed_data['תאריך'].dt.year
        
        monthly_analysis = self.processed_data.groupby(['שנה', 'חודש']).agg({
            'כמות_מוזמנת': 'sum',
            'כמות_נמכרה': 'sum',
            'מחיר_יחידה': 'mean',
            'מחיר_מכירה': 'mean'
        }).reset_index()
        
        # חישוב רווח חודשי
        monthly_analysis['רווח_חודשי'] = (
            (monthly_analysis['מחיר_מכירה'] - monthly_analysis['מחיר_יחידה']) * 
            monthly_analysis['כמות_נמכרה']
        )
        
        return monthly_analysis