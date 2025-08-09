#!/usr/bin/env python3
"""
סקריפט הרצה מהיר למערכת הזמנות ירקות
"""

import pandas as pd
from ai_engine import VegetableOrderingAI
from data_processor import DataProcessor

def main():
    print("🥬 מערכת הזמנות ירקות עם בינה מלאכותית")
    print("=" * 50)
    
    # אתחול מערכות
    ai_engine = VegetableOrderingAI()
    data_processor = DataProcessor()
    
    # יצירת נתוני דוגמה
    print("📊 יוצר נתוני דוגמה...")
    orders_df, sales_df = data_processor.create_sample_data(days=30)
    
    print(f"✅ נוצרו {len(orders_df)} רשומות הזמנות")
    print(f"✅ נוצרו {len(sales_df)} רשומות מכירות")
    
    # אימון מודל
    print("\n🤖 מאמן מודל בינה מלאכותית...")
    result = ai_engine.train_model(orders_df, sales_df)
    
    print(f"✅ מודל אומן בהצלחה!")
    print(f"📈 דיוק (R²): {result['performance']['R2']:.3f}")
    print(f"📊 שגיאה ממוצעת: {result['performance']['MAE']:.2f}")
    
    # תחזית ביקוש
    print("\n🔮 יוצר תחזית ביקוש...")
    vegetables = orders_df['שם_ירק'].unique()
    
    for veg in vegetables[:3]:  # רק 3 ירקות לדוגמה
        print(f"\n🥬 תחזית עבור {veg}:")
        
        # תחזית ביקוש
        demand_forecast = ai_engine.predict_demand(orders_df, sales_df, 7, veg)
        
        # חישוב הזמנה אופטימלית
        optimal_order = ai_engine.calculate_optimal_order(orders_df, sales_df, veg, 7)
        
        print(f"   📦 הזמנה מומלצת: {optimal_order['הזמנה_מומלצת']:.0f} יחידות")
        print(f"   📊 ביקוש ממוצע יומי: {optimal_order['ביקוש_ממוצע_יומי']:.1f} יחידות")
        print(f"   🛡️ מלאי ביטחון: {optimal_order['מלאי_ביטחון']:.1f} יחידות")
        
        # הצגת תחזית יומית
        print("   📅 תחזית יומית:")
        for i, forecast in enumerate(demand_forecast[:3]):  # רק 3 ימים ראשונים
            date_str = forecast['תאריך'].strftime('%Y-%m-%d')
            print(f"      {date_str}: {forecast['תחזית_ביקוש']:.1f} יחידות")
    
    # ניתוח נתונים
    print("\n📋 ניתוח נתונים:")
    summary = data_processor.get_data_summary()
    
    print(f"📊 סה\"כ הזמנות: {summary['סטטיסטיקות_הזמנות']['סה"כ_הזמנות']:,.0f}")
    print(f"💰 סה\"כ מכירות: {summary['סטטיסטיקות_מכירות']['סה"כ_מכירות']:,.0f}")
    print(f"💵 רווח כולל: ₪{summary['רווחיות']['סה"כ_רווח']:,.0f}")
    
    # שמירת מודלים
    print("\n💾 שומר מודלים...")
    ai_engine.save_models()
    print("✅ מודלים נשמרו בהצלחה!")
    
    print("\n🎉 המערכת מוכנה לשימוש!")
    print("הפעל 'streamlit run app.py' כדי לפתוח את הממשק הגרפי")

if __name__ == "__main__":
    main()