import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

st.set_page_config(page_title="Dashboard Churn - TelcoConnect", layout="wide")
st.title("📊 Dashboard Analítico Personalizado - Caso Churn")
st.markdown("### Empresa de Telecomunicaciones: TelcoConnect S.A. (Código Final: 084)")
st.write("Herramienta interactiva para el monitoreo del abandono de clientes.")

# Verificar si el archivo existe en la carpeta
if not os.path.exists('dataset_personal.csv'):
    st.error("🚨 ERROR CRÍTICO: No se encuentra el archivo 'dataset_personal.csv'.")
else:
    df = pd.read_csv('dataset_personal.csv')
    
    # --- FILTRO EN LA BARRA LATERAL ---
    st.sidebar.header("Filtros del Negocio")
    tipo_plan = st.sidebar.multiselect("Selecciona el Tipo de Plan:", options=df['Tipo_Plan'].unique(), default=df['Tipo_Plan'].unique())
    df_filtrado = df[df['Tipo_Plan'].isin(tipo_plan)]
    
    # =========================================================================
    # VISUALIZACIÓN 1: INDICADOR KPI (Métrica principal)
    # =========================================================================
    st.markdown("#### 📈 Visualización 1: Indicador KPI")
    tasa_churn = (df_filtrado['Abandono'].sum() / len(df_filtrado)) * 100
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="Porcentaje de Abandono (Tasa Churn)", value=f"{tasa_churn:.2f} %")
    with col2:
        st.metric(label="Total de Clientes Analizados", value=len(df_filtrado))
    with col3:
        st.metric(label="Total de Clientes en Riesgo (Churn)", value=int(df_filtrado['Abandono'].sum()))
        
    st.markdown("---")
    
    # Columnas para organizar gráficos
    col_izq, col_der = st.columns(2)
    
    # =========================================================================
    # VISUALIZACIÓN 2: GRÁFICO COMPARATIVO (BARRAS)
    # =========================================================================
    with col_izq:
        st.markdown("#### 💸 Visualización 2: Pago Mensual Promedio por Estado")
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        pago_promedio = df_filtrado.groupby('Abandono')['Pago_Mensual'].mean().reset_index()
        sns.barplot(x='Abandono', y='Pago_Mensual', data=pago_promedio, palette='Set2', ax=ax2)
        ax2.set_xticklabels(['Activos', 'Churn'])
        ax2.set_ylabel('Pago Mensual Promedio')
        ax2.set_xlabel('')
        st.pyplot(fig2)

    # =========================================================================
    # VISUALIZACIÓN 3: DISTRIBUCIÓN ESTADÍSTICA (BOXPLOT)
    # =========================================================================
    with col_der:
        st.markdown("#### ⚠️ Visualización 3: Distribución de Tasa de Reclamos")
        fig3, ax3 = plt.subplots(figsize=(6, 4))
        sns.boxplot(x='Abandono', y='Tasa_Reclamos_Por_Mes', data=df_filtrado, palette='Pastel1', ax=ax3)
        ax3.set_xticklabels(['Activos', 'Churn'])
        ax3.set_ylabel('Tasa de Reclamos por Mes')
        ax3.set_xlabel('')
        st.pyplot(fig3)
        
    st.markdown("---")
    
    # =========================================================================
    # VISUALIZACIÓN 4: VISUALIZACIÓN LIBRE (HEATMAP)
    # =========================================================================
    st.markdown("#### 🧮 Visualización 4: Mapa de Calor de Correlaciones Numéricas (Heatmap)")
    fig4, ax4 = plt.subplots(figsize=(10, 4))
    columnas_num = df_filtrado.select_dtypes(include=['float64', 'int64'])
    sns.heatmap(columnas_num.corr(), annot=True, cmap='coolwarm', fmt='.2f', ax=ax4, linewidths=0.5)
    st.pyplot(fig4)
    
    st.markdown("---")
    
    # =========================================================================
    # PASO 2. STORYTELLING DE DATOS (Texto exacto solicitado)
    # =========================================================================
    st.markdown("## 📖 Paso 2. Storytelling de Datos")
    
    col_h, col_r = st.columns(2)
    
    with col_h:
        st.info("""#### 🔍 Hallazgos principales
* **Hallazgo 1 (Impacto del Precio):** Los clientes en situación de abandono (Churn) registran un pago mensual promedio significativamente más alto que los clientes leales, vinculando las tarifas elevadas con la deserción.
* **Hallazgo 2 (Punto Crítico de Quejas):** El análisis estadístico distribucional muestra que el grupo que se va concentra una tasa de reclamos por mes hasta tres veces superior a los usuarios activos, evidenciando una grave ruptura en la experiencia de servicio.
* **Hallazgo 3 (Uso Ineficiente del Plan):** Se detectó un patrón crítico de "Inactividad de Datos"; usuarios que pagan recibos altos pero consumen muy pocos gigabytes mensuales muestran la máxima probabilidad de migrar a corto plazo con la competencia.""")
                
    with col_r:
        st.success("""#### 💡 Recomendaciones
* **Recomendación 1 (Alertas de KPI):** Configurar alertas automáticas en tiempo real en el CRM central cuando el indicador global de la tasa de abandono supere los límites de seguridad de la organización.
* **Recomendación 2 (Ajuste Comercial Tarifario):** Diseñar ofertas preventivas automáticas para migrar a planes más económicos o brindar bonos a los usuarios detectados con baja actividad antes de que decidan rescindir su contrato.
* **Recomendación 3 (Soporte Técnico VIP):** Implementar un protocolo de intervención rápida y prioritaria para las cuentas cuya tasa mensual de reclamos empiece a subir de forma atípica.""")