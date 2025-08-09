#!/usr/bin/env python3
"""
סקריפט בדיקה מהירה למערכת הזמנות ירקות
"""

import sys
import traceback

def test_imports():
    """בדיקת ייבוא ספריות"""
    print("🔍 בודק ייבוא ספריות...")
    
    try:
        import pandas as pd
        print("✅ pandas")
    except ImportError as e:
        print(f"❌ pandas: {e}")
        return False
    
    try:
        import numpy as np
        print("✅ numpy")
    except ImportError as e:
        print(f"❌ numpy: {e}")
        return False
    
    try:
        import sklearn
        print("✅ scikit-learn")
    except ImportError as e:
        print(f"❌ scikit-learn: {e}")
        return False
    
    try:
        import streamlit as st
        print("✅ streamlit")
    except ImportError as e:
        print(f"❌ streamlit: {e}")
        return False
    
    try:
        import plotly
        print("✅ plotly")
    except ImportError as e:
        print(f"❌ plotly: {e}")
        return False
    
    return True

def test_system_modules():
    """בדיקת מודולי המערכת"""
    print("\n🔍 בודק מודולי מערכת...")
    
    try:
        from ai_engine import VegetableOrderingAI
        print("✅ ai_engine")
    except ImportError as e:
        print(f"❌ ai_engine: {e}")
        return False
    
    try:
        from data_processor import DataProcessor
        print("✅ data_processor")
    except ImportError as e:
        print(f"❌ data_processor: {e}")
        return False
    
    try:
        import config
        print("✅ config")
    except ImportError as e:
        print(f"❌ config: {e}")
        return False
    
    return True

def test_basic_functionality():
    """בדיקת פונקציונליות בסיסית"""
    print("\n🔍 בודק פונקציונליות בסיסית...")
    
    try:
        from ai_engine import VegetableOrderingAI
        from data_processor import DataProcessor
        
        # יצירת אובייקטים
        ai_engine = VegetableOrderingAI()
        data_processor = DataProcessor()
        
        print("✅ יצירת אובייקטים")
        
        # יצירת נתוני דוגמה
        orders_df, sales_df = data_processor.create_sample_data(days=7)
        
        if len(orders_df) > 0 and len(sales_df) > 0:
            print(f"✅ יצירת נתוני דוגמה ({len(orders_df)} רשומות)")
        else:
            print("❌ יצירת נתוני דוגמה")
            return False
        
        # אימון מודל בסיסי
        result = ai_engine.train_model(orders_df, sales_df)
        
        if 'performance' in result:
            print(f"✅ אימון מודל (R²: {result['performance']['R2']:.3f})")
        else:
            print("❌ אימון מודל")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ שגיאה בפונקציונליות בסיסית: {e}")
        traceback.print_exc()
        return False

def main():
    """פונקציה ראשית"""
    print("🥬 בדיקת מערכת הזמנות ירקות")
    print("=" * 40)
    
    # בדיקת ייבוא
    if not test_imports():
        print("\n❌ נכשל ייבוא ספריות")
        return False
    
    # בדיקת מודולי מערכת
    if not test_system_modules():
        print("\n❌ נכשל ייבוא מודולי מערכת")
        return False
    
    # בדיקת פונקציונליות
    if not test_basic_functionality():
        print("\n❌ נכשלה בדיקת פונקציונליות")
        return False
    
    print("\n🎉 כל הבדיקות עברו בהצלחה!")
    print("המערכת מוכנה לשימוש.")
    print("\nהפעל 'streamlit run app.py' כדי לפתוח את הממשק הגרפי")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)