import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime, timedelta
import os

from ai_engine import VegetableOrderingAI
from data_processor import DataProcessor

# הגדרת דף
st.set_page_config(
    page_title="מערכת הזמנות ירקות עם בינה מלאכותית",
    page_icon="🥬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS מותאם לעברית
st.markdown("""
<style>
    .main-header {
        text-align: center;
        color: #2E8B57;
        font-size: 2.5rem;
        margin-bottom: 2rem;
    }
    .sub-header {
        color: #228B22;
        font-size: 1.5rem;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f8f0;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #2E8B57;
        margin: 0.5rem 0;
    }
    .prediction-card {
        background-color: #e8f5e8;
        padding: 1rem;
        border-radius: 10px;
        border: 2px solid #228B22;
        margin: 0.5rem 0;
    }
    .stAlert {
        background-color: #fff3cd;
        border-color: #ffeaa7;
    }
</style>
""", unsafe_allow_html=True)

# כותרת ראשית
st.markdown('<h1 class="main-header">🥬 מערכת הזמנות ירקות עם בינה מלאכותית</h1>', unsafe_allow_html=True)

# אתחול מערכות
@st.cache_resource
def init_systems():
    return VegetableOrderingAI(), DataProcessor()

ai_engine, data_processor = init_systems()

# סיידבר
st.sidebar.markdown("## ⚙️ הגדרות מערכת")

# בחירת פעולה
action = st.sidebar.selectbox(
    "בחר פעולה:",
    ["📊 טעינת נתונים", "🤖 אימון מודל", "📈 תחזיות והזמנות", "📋 ניתוח נתונים", "💾 נתוני דוגמה"]
)

if action == "📊 טעינת נתונים":
    st.markdown('<h2 class="sub-header">📊 טעינת נתונים</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### דוח הזמנות")
        orders_file = st.file_uploader(
            "העלה קובץ דוח הזמנות (CSV/Excel)",
            type=['csv', 'xlsx', 'xls'],
            key="orders"
        )
        
        if orders_file is not None:
            try:
                if data_processor.load_orders_data(orders_file):
                    st.success("✅ דוח הזמנות נטען בהצלחה!")
                    st.write(f"מספר רשומות: {len(data_processor.orders_data)}")
                else:
                    st.error("❌ שגיאה בטעינת דוח הזמנות")
            except Exception as e:
                st.error(f"❌ שגיאה: {str(e)}")
    
    with col2:
        st.markdown("### דוח מכירות")
        sales_file = st.file_uploader(
            "העלה קובץ דוח מכירות (CSV/Excel)",
            type=['csv', 'xlsx', 'xls'],
            key="sales"
        )
        
        if sales_file is not None:
            try:
                if data_processor.load_sales_data(sales_file):
                    st.success("✅ דוח מכירות נטען בהצלחה!")
                    st.write(f"מספר רשומות: {len(data_processor.sales_data)}")
                else:
                    st.error("❌ שגיאה בטעינת דוח מכירות")
            except Exception as e:
                st.error(f"❌ שגיאה: {str(e)}")
    
    # הצגת נתונים
    if data_processor.orders_data is not None and data_processor.sales_data is not None:
        st.markdown("### 📋 תצוגת נתונים")
        
        tab1, tab2, tab3 = st.tabs(["הזמנות", "מכירות", "מיזוג"])
        
        with tab1:
            st.dataframe(data_processor.orders_data.head(10))
        
        with tab2:
            st.dataframe(data_processor.sales_data.head(10))
        
        with tab3:
            merged_data = data_processor.merge_data()
            st.dataframe(merged_data.head(10))

elif action == "🤖 אימון מודל":
    st.markdown('<h2 class="sub-header">🤖 אימון מודל בינה מלאכותית</h2>', unsafe_allow_html=True)
    
    if data_processor.orders_data is None or data_processor.sales_data is None:
        st.warning("⚠️ יש לטעון קודם נתוני הזמנות ומכירות")
    else:
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### אימון מודל כללי")
            if st.button("🚀 אמן מודל לכל הירקות", type="primary"):
                with st.spinner("מאמן מודל..."):
                    try:
                        result = ai_engine.train_model(data_processor.orders_data, data_processor.sales_data)
                        st.success("✅ מודל כללי אומן בהצלחה!")
                        
                        # הצגת ביצועים
                        performance = result['performance']
                        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                        st.write(f"**דיוק (R²):** {performance['R2']:.3f}")
                        st.write(f"**שגיאה ממוצעת:** {performance['MAE']:.2f}")
                        st.write(f"**שגיאה ריבועית ממוצעת:** {performance['MSE']:.2f}")
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                    except Exception as e:
                        st.error(f"❌ שגיאה באימון: {str(e)}")
        
        with col2:
            st.markdown("### אימון מודל לירק ספציפי")
            vegetables = data_processor.orders_data['שם_ירק'].unique()
            selected_veg = st.selectbox("בחר ירק:", vegetables)
            
            if st.button(f"🚀 אמן מודל ל{selected_veg}"):
                with st.spinner(f"מאמן מודל ל{selected_veg}..."):
                    try:
                        result = ai_engine.train_model(data_processor.orders_data, data_processor.sales_data, selected_veg)
                        st.success(f"✅ מודל ל{selected_veg} אומן בהצלחה!")
                        
                        # הצגת ביצועים
                        performance = result['performance']
                        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                        st.write(f"**דיוק (R²):** {performance['R2']:.3f}")
                        st.write(f"**שגיאה ממוצעת:** {performance['MAE']:.2f}")
                        st.write(f"**שגיאה ריבועית ממוצעת:** {performance['MSE']:.2f}")
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                    except Exception as e:
                        st.error(f"❌ שגיאה באימון: {str(e)}")
        
        # שמירת מודלים
        if st.button("💾 שמור מודלים"):
            try:
                ai_engine.save_models()
                st.success("✅ מודלים נשמרו בהצלחה!")
            except Exception as e:
                st.error(f"❌ שגיאה בשמירה: {str(e)}")

elif action == "📈 תחזיות והזמנות":
    st.markdown('<h2 class="sub-header">📈 תחזיות והזמנות</h2>', unsafe_allow_html=True)
    
    if data_processor.orders_data is None or data_processor.sales_data is None:
        st.warning("⚠️ יש לטעון קודם נתוני הזמנות ומכירות")
    else:
        # בחירת ירק
        vegetables = data_processor.orders_data['שם_ירק'].unique()
        selected_vegetable = st.selectbox("בחר ירק לתחזית:", vegetables)
        
        # הגדרות תחזית
        col1, col2 = st.columns(2)
        
        with col1:
            days_ahead = st.slider("מספר ימים לתחזית:", 1, 30, 7)
        
        with col2:
            confidence_level = st.selectbox("רמת ביטחון:", ["90%", "95%", "99%"])
        
        if st.button("🔮 צור תחזית", type="primary"):
            with st.spinner("יוצר תחזית..."):
                try:
                    # תחזית ביקוש
                    demand_forecast = ai_engine.predict_demand(
                        data_processor.orders_data, 
                        data_processor.sales_data, 
                        days_ahead, 
                        selected_vegetable
                    )
                    
                    # חישוב הזמנה אופטימלית
                    optimal_order = ai_engine.calculate_optimal_order(
                        data_processor.orders_data, 
                        data_processor.sales_data, 
                        selected_vegetable, 
                        days_ahead
                    )
                    
                    # הצגת תוצאות
                    st.markdown('<div class="prediction-card">', unsafe_allow_html=True)
                    st.markdown(f"### 🎯 הזמנה מומלצת ל{selected_vegetable}")
                    st.write(f"**כמות מומלצת:** {optimal_order['הזמנה_מומלצת']:.0f} יחידות")
                    st.write(f"**ביקוש ממוצע יומי:** {optimal_order['ביקוש_ממוצע_יומי']:.1f} יחידות")
                    st.write(f"**מלאי ביטחון:** {optimal_order['מלאי_ביטחון']:.1f} יחידות")
                    st.write(f"**רמת ביטחון:** {optimal_order['רמת_ביטחון']}")
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    # גרף תחזית
                    forecast_df = pd.DataFrame(demand_forecast)
                    fig = px.line(
                        forecast_df, 
                        x='תאריך', 
                        y='תחזית_ביקוש',
                        title=f"תחזית ביקוש ל{selected_vegetable} - {days_ahead} ימים הבאים",
                        labels={'תחזית_ביקוש': 'תחזית ביקוש', 'תאריך': 'תאריך'}
                    )
                    fig.update_layout(height=400)
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # טבלת תחזית מפורטת
                    st.markdown("### 📊 תחזית מפורטת")
                    forecast_table = forecast_df.copy()
                    forecast_table['תאריך'] = forecast_table['תאריך'].dt.strftime('%Y-%m-%d')
                    forecast_table['תחזית_ביקוש'] = forecast_table['תחזית_ביקוש'].round(1)
                    forecast_table['ביטחון'] = (forecast_table['ביטחון'] * 100).round(1).astype(str) + '%'
                    st.dataframe(forecast_table)
                    
                except Exception as e:
                    st.error(f"❌ שגיאה ביצירת תחזית: {str(e)}")

elif action == "📋 ניתוח נתונים":
    st.markdown('<h2 class="sub-header">📋 ניתוח נתונים</h2>', unsafe_allow_html=True)
    
    if data_processor.orders_data is None or data_processor.sales_data is None:
        st.warning("⚠️ יש לטעון קודם נתוני הזמנות ומכירות")
    else:
        # סיכום נתונים
        summary = data_processor.get_data_summary()
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.write("**סה\"כ הזמנות:**")
            st.write(f"{summary['סטטיסטיקות_הזמנות']['סה"כ_הזמנות']:,.0f}")
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.write("**סה\"כ מכירות:**")
            st.write(f"{summary['סטטיסטיקות_מכירות']['סה"כ_מכירות']:,.0f}")
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col3:
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.write("**רווח כולל:**")
            st.write(f"₪{summary['רווחיות']['סה"כ_רווח']:,.0f}")
            st.markdown('</div>', unsafe_allow_html=True)
        
        # ניתוח לפי ירק
        st.markdown("### 🥬 ניתוח לפי ירק")
        selected_veg_analysis = st.selectbox("בחר ירק לניתוח:", summary['סוגי_ירקות']['רשימה'])
        
        if selected_veg_analysis:
            analysis = data_processor.get_vegetable_analysis(selected_veg_analysis)
            
            if analysis:
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                    st.write(f"**סטטיסטיקות {selected_veg_analysis}:**")
                    st.write(f"סה\"כ הזמנות: {analysis['סטטיסטיקות_כלליות']['סה"כ_הזמנות']:,.0f}")
                    st.write(f"סה\"כ מכירות: {analysis['סטטיסטיקות_כלליות']['סה"כ_מכירות']:,.0f}")
                    st.write(f"אחוז מכירה: {analysis['סטטיסטיקות_כלליות']['אחוז_מכירה']:.1f}%")
                    st.markdown('</div>', unsafe_allow_html=True)
                
                with col2:
                    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                    st.write(f"**רווחיות {selected_veg_analysis}:**")
                    st.write(f"רווח כולל: ₪{analysis['רווחיות']['רווח_כולל']:,.0f}")
                    st.write(f"רווח ממוצע ליחידה: ₪{analysis['רווחיות']['רווח_ממוצע_ליחידה']:.2f}")
                    st.write(f"מחיר מכירה ממוצע: ₪{analysis['רווחיות']['מחיר_מכירה_ממוצע']:.2f}")
                    st.markdown('</div>', unsafe_allow_html=True)
        
        # גרפים
        st.markdown("### 📈 גרפים")
        
        tab1, tab2, tab3 = st.tabs(["מגמות יומיות", "ניתוח שבועי", "ניתוח חודשי"])
        
        with tab1:
            # גרף מגמות יומיות
            merged_data = data_processor.merge_data()
            daily_data = merged_data.groupby('תאריך').agg({
                'כמות_מוזמנת': 'sum',
                'כמות_נמכרה': 'sum'
            }).reset_index()
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=daily_data['תאריך'], y=daily_data['כמות_מוזמנת'], 
                                   name='הזמנות', line=dict(color='blue')))
            fig.add_trace(go.Scatter(x=daily_data['תאריך'], y=daily_data['כמות_נמכרה'], 
                                   name='מכירות', line=dict(color='green')))
            fig.update_layout(title='מגמות יומיות - הזמנות vs מכירות', height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        with tab2:
            # ניתוח שבועי
            weekly_data = data_processor.get_weekly_analysis()
            fig = px.bar(weekly_data, x='שבוע', y='רווח_שבועי', 
                        title='רווח שבועי', color='שנה')
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        with tab3:
            # ניתוח חודשי
            monthly_data = data_processor.get_monthly_analysis()
            fig = px.bar(monthly_data, x='חודש', y='רווח_חודשי', 
                        title='רווח חודשי', color='שנה')
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)

elif action == "💾 נתוני דוגמה":
    st.markdown('<h2 class="sub-header">💾 יצירת נתוני דוגמה</h2>', unsafe_allow_html=True)
    
    days = st.slider("מספר ימים ליצירת נתונים:", 7, 90, 30)
    
    if st.button("🎲 צור נתוני דוגמה", type="primary"):
        with st.spinner("יוצר נתוני דוגמה..."):
            try:
                orders_df, sales_df = data_processor.create_sample_data(days)
                
                st.success(f"✅ נוצרו נתוני דוגמה ל-{days} ימים!")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("### דוח הזמנות (דוגמה)")
                    st.dataframe(orders_df.head(10))
                    
                    # שמירת קובץ
                    csv_orders = orders_df.to_csv(index=False, encoding='utf-8-sig')
                    st.download_button(
                        label="📥 הורד דוח הזמנות",
                        data=csv_orders,
                        file_name=f"דוח_הזמנות_דוגמה_{days}_ימים.csv",
                        mime="text/csv"
                    )
                
                with col2:
                    st.markdown("### דוח מכירות (דוגמה)")
                    st.dataframe(sales_df.head(10))
                    
                    # שמירת קובץ
                    csv_sales = sales_df.to_csv(index=False, encoding='utf-8-sig')
                    st.download_button(
                        label="📥 הורד דוח מכירות",
                        data=csv_sales,
                        file_name=f"דוח_מכירות_דוגמה_{days}_ימים.csv",
                        mime="text/csv"
                    )
                
                # הצגת סיכום
                summary = data_processor.get_data_summary()
                st.markdown("### 📊 סיכום נתוני הדוגמה")
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("סה\"כ הזמנות", f"{summary['סטטיסטיקות_הזמנות']['סה"כ_הזמנות']:,.0f}")
                
                with col2:
                    st.metric("סה\"כ מכירות", f"{summary['סטטיסטיקות_מכירות']['סה"כ_מכירות']:,.0f}")
                
                with col3:
                    st.metric("רווח כולל", f"₪{summary['רווחיות']['סה"כ_רווח']:,.0f}")
                
            except Exception as e:
                st.error(f"❌ שגיאה ביצירת נתוני דוגמה: {str(e)}")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666;'>
        <p>🥬 מערכת הזמנות ירקות עם בינה מלאכותית | פותח עם ❤️ ב-Python</p>
    </div>
    """, 
    unsafe_allow_html=True
)