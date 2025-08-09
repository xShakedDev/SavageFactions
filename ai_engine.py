import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import os
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

class VegetableOrderingAI:
    """
    מערכת בינה מלאכותית לחישוב הזמנות ירקות
    """
    
    def __init__(self):
        self.models = {}
        self.scalers = {}
        self.feature_importance = {}
        self.model_performance = {}
        
    def prepare_features(self, orders_df, sales_df):
        """
        הכנת תכונות למודל הבינה המלאכותית
        """
        # מיזוג נתוני הזמנות ומכירות
        merged_df = pd.merge(orders_df, sales_df, on=['תאריך', 'שם_ירק'], how='outer')
        merged_df = merged_df.fillna(0)
        
        # המרת תאריך
        merged_df['תאריך'] = pd.to_datetime(merged_df['תאריך'])
        merged_df['יום_בשבוע'] = merged_df['תאריך'].dt.dayofweek
        merged_df['חודש'] = merged_df['תאריך'].dt.month
        merged_df['שבוע_בשנה'] = merged_df['תאריך'].dt.isocalendar().week
        
        # חישוב תכונות נוספות
        merged_df['יחס_מכירה_הזמנה'] = merged_df['כמות_נמכרה'] / (merged_df['כמות_מוזמנת'] + 1)
        merged_df['רווח_יחידה'] = merged_df['מחיר_מכירה'] - merged_df['מחיר_יחידה']
        
        # חישוב ממוצעים נעים
        for vegetable in merged_df['שם_ירק'].unique():
            veg_data = merged_df[merged_df['שם_ירק'] == vegetable].sort_values('תאריך')
            merged_df.loc[merged_df['שם_ירק'] == vegetable, 'ממוצע_מכירות_7_ימים'] = \
                veg_data['כמות_נמכרה'].rolling(window=7, min_periods=1).mean().values
            merged_df.loc[merged_df['שם_ירק'] == vegetable, 'ממוצע_הזמנות_7_ימים'] = \
                veg_data['כמות_מוזמנת'].rolling(window=7, min_periods=1).mean().values
        
        return merged_df
    
    def train_model(self, orders_df, sales_df, vegetable_name=None):
        """
        אימון מודל בינה מלאכותית
        """
        # הכנת נתונים
        data = self.prepare_features(orders_df, sales_df)
        
        if vegetable_name:
            data = data[data['שם_ירק'] == vegetable_name]
        
        # בחירת תכונות
        features = ['יום_בשבוע', 'חודש', 'שבוע_בשנה', 'מחיר_יחידה', 'מחיר_מכירה',
                   'ממוצע_מכירות_7_ימים', 'ממוצע_הזמנות_7_ימים', 'יחס_מכירה_הזמנה']
        
        X = data[features].fillna(0)
        y = data['כמות_נמכרה']
        
        # חלוקה לנתוני אימון ובדיקה
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # נרמול נתונים
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        # אימון מודל Random Forest
        model = RandomForestRegressor(n_estimators=100, random_state=42)
        model.fit(X_train_scaled, y_train)
        
        # הערכת ביצועים
        y_pred = model.predict(X_test_scaled)
        mae = mean_absolute_error(y_test, y_pred)
        mse = mean_squared_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        # שמירת מודל ומידע
        model_key = vegetable_name if vegetable_name else 'כל_הירקות'
        self.models[model_key] = model
        self.scalers[model_key] = scaler
        self.feature_importance[model_key] = dict(zip(features, model.feature_importances_))
        self.model_performance[model_key] = {
            'MAE': mae,
            'MSE': mse,
            'R2': r2
        }
        
        return {
            'model': model,
            'scaler': scaler,
            'features': features,
            'performance': self.model_performance[model_key]
        }
    
    def predict_demand(self, orders_df, sales_df, days_ahead=7, vegetable_name=None):
        """
        תחזית ביקוש לימים הבאים
        """
        if vegetable_name and vegetable_name not in self.models:
            self.train_model(orders_df, sales_df, vegetable_name)
        elif not vegetable_name and 'כל_הירקות' not in self.models:
            self.train_model(orders_df, sales_df)
        
        model_key = vegetable_name if vegetable_name else 'כל_הירקות'
        model = self.models[model_key]
        scaler = self.scalers[model_key]
        
        # יצירת תאריכים עתידיים
        last_date = max(sales_df['תאריך']) if not sales_df.empty else datetime.now()
        future_dates = [last_date + timedelta(days=i+1) for i in range(days_ahead)]
        
        predictions = []
        for date in future_dates:
            # הכנת תכונות לתאריך עתידי
            features = {
                'יום_בשבוע': date.weekday(),
                'חודש': date.month,
                'שבוע_בשנה': date.isocalendar()[1],
                'מחיר_יחידה': orders_df['מחיר_יחידה'].mean() if not orders_df.empty else 0,
                'מחיר_מכירה': sales_df['מחיר_מכירה'].mean() if not sales_df.empty else 0,
                'ממוצע_מכירות_7_ימים': sales_df['כמות_נמכרה'].tail(7).mean() if len(sales_df) >= 7 else 0,
                'ממוצע_הזמנות_7_ימים': orders_df['כמות_מוזמנת'].tail(7).mean() if len(orders_df) >= 7 else 0,
                'יחס_מכירה_הזמנה': 0.8  # ערך ברירת מחדל
            }
            
            X_future = pd.DataFrame([features])
            X_future_scaled = scaler.transform(X_future)
            prediction = model.predict(X_future_scaled)[0]
            
            predictions.append({
                'תאריך': date,
                'תחזית_ביקוש': max(0, round(prediction, 2)),
                'ביטחון': self._calculate_confidence(model, X_future_scaled)
            })
        
        return predictions
    
    def calculate_optimal_order(self, orders_df, sales_df, vegetable_name, days_ahead=7):
        """
        חישוב הזמנה אופטימלית
        """
        # תחזית ביקוש
        demand_forecast = self.predict_demand(orders_df, sales_df, days_ahead, vegetable_name)
        
        # חישוב ממוצע ביקוש יומי
        avg_daily_demand = np.mean([p['תחזית_ביקוש'] for p in demand_forecast])
        
        # חישוב סטיית תקן לביטחון
        std_demand = np.std([p['תחזית_ביקוש'] for p in demand_forecast])
        
        # חישוב רמת שירות (95% ביטחון)
        safety_stock = 1.96 * std_demand
        
        # חישוב הזמנה אופטימלית
        optimal_order = avg_daily_demand * days_ahead + safety_stock
        
        # התאמה לפי זמינות ומגבלות
        optimal_order = max(0, round(optimal_order, 2))
        
        return {
            'ירק': vegetable_name,
            'הזמנה_מומלצת': optimal_order,
            'ביקוש_ממוצע_יומי': round(avg_daily_demand, 2),
            'מלאי_ביטחון': round(safety_stock, 2),
            'תחזית_7_ימים': demand_forecast,
            'רמת_ביטחון': '95%'
        }
    
    def _calculate_confidence(self, model, X):
        """
        חישוב רמת ביטחון בתחזית
        """
        # שימוש בסטיית התקן של העצים ב-Random Forest
        predictions = []
        for estimator in model.estimators_:
            predictions.append(estimator.predict(X)[0])
        
        confidence = 1 - (np.std(predictions) / (np.mean(predictions) + 1e-8))
        return min(1.0, max(0.0, confidence))
    
    def save_models(self, path='models/'):
        """
        שמירת מודלים מאומנים
        """
        os.makedirs(path, exist_ok=True)
        
        for model_key, model in self.models.items():
            model_file = os.path.join(path, f'{model_key}_model.pkl')
            scaler_file = os.path.join(path, f'{model_key}_scaler.pkl')
            
            joblib.dump(model, model_file)
            joblib.dump(self.scalers[model_key], scaler_file)
    
    def load_models(self, path='models/'):
        """
        טעינת מודלים מאומנים
        """
        if not os.path.exists(path):
            return False
        
        for model_file in os.listdir(path):
            if model_file.endswith('_model.pkl'):
                model_key = model_file.replace('_model.pkl', '')
                scaler_file = os.path.join(path, f'{model_key}_scaler.pkl')
                
                if os.path.exists(scaler_file):
                    self.models[model_key] = joblib.load(os.path.join(path, model_file))
                    self.scalers[model_key] = joblib.load(scaler_file)
        
        return len(self.models) > 0
    
    def get_model_insights(self, vegetable_name=None):
        """
        קבלת תובנות מהמודל
        """
        model_key = vegetable_name if vegetable_name else 'כל_הירקות'
        
        if model_key not in self.models:
            return None
        
        insights = {
            'ביצועים': self.model_performance.get(model_key, {}),
            'חשיבות_תכונות': self.feature_importance.get(model_key, {}),
            'המלצות': self._generate_recommendations(model_key)
        }
        
        return insights
    
    def _generate_recommendations(self, model_key):
        """
        יצירת המלצות על בסיס המודל
        """
        importance = self.feature_importance.get(model_key, {})
        recommendations = []
        
        if importance.get('יום_בשבוע', 0) > 0.1:
            recommendations.append("יש דפוסים ברורים לפי ימי השבוע")
        
        if importance.get('חודש', 0) > 0.1:
            recommendations.append("יש השפעה עונתית על המכירות")
        
        if importance.get('מחיר_מכירה', 0) > 0.1:
            recommendations.append("המחיר משפיע משמעותית על הביקוש")
        
        return recommendations