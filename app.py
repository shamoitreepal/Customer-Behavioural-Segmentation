
import streamlit as st
import pandas as pd
import plotly.express as px

# ==================================================
# CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Customer Analytics",
    page_icon="📊",
    layout="wide"
)

# ==================================================
# LOAD DATA
# ==================================================

@st.cache_data
def load_data():

    seg = pd.read_csv("dashboard/customer_segmentation_dashboard.csv")
    churn = pd.read_csv("dashboard/customer_churn_dashboard.csv")
    retention = pd.read_csv("dashboard/cohort_retention_dashboard.csv")

    clv = pd.read_csv("dashboard/customer_lifetime_value.csv")
    shap_data = pd.read_csv("dashboard/shap_feature_importance.csv")
    strategy = pd.read_csv("dashboard/retention_strategy.csv")
    priority = pd.read_csv("dashboard/retention_priority_summary.csv")

    if "Predicted_Churn" not in churn.columns:
        churn["Predicted_Churn"] = (
            churn["Predicted_Churn_Probability"] >= 0.5
        ).astype(int)

    return seg, churn, retention, clv, shap_data, strategy, priority


seg, churn, retention, clv, shap_data, strategy, priority = load_data()

# ==================================================
# HEADER
# ==================================================

st.title("Customer Behavioural Segmentation & Predictive Analytics")

st.caption(
    "Customer segmentation | Retention analytics | "
    "Churn prediction | Customer value intelligence"
)

st.divider()

# ==================================================
# NAVIGATION
# ==================================================

pages = [
    "Customer Segmentation",
    "Customer Retention",
    "Churn Analysis",
    "Churn Explainability",
    "Customer Lifetime Value",
    "Retention Strategy"
]

page = st.sidebar.radio("Navigation", pages)

st.sidebar.divider()
st.sidebar.caption("Customer Analytics Project")
st.sidebar.caption("Python | Scikit-learn | SHAP | Streamlit")

# ==================================================
# PAGE 1: CUSTOMER SEGMENTATION
# ==================================================

if page == "Customer Segmentation":

    st.header("Customer Segmentation")

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Customers", f"{seg.CustomerID.nunique():,}")
    c2.metric("Customer Segments", seg.Cluster.nunique())
    c3.metric("Total Revenue", f"{seg.Monetary.sum():,.0f}")

    profile = seg.groupby("Cluster").agg(
        Customers=("CustomerID", "count"),
        Recency=("Recency", "mean"),
        Frequency=("Frequency", "mean"),
        Monetary=("Monetary", "mean"),
        Average_Order_Value=("Average_Order_Value", "mean")
    ).reset_index()

    profile["Cluster"] = profile["Cluster"].astype(str)

    st.subheader("Average Revenue by Customer Segment")

    fig = px.bar(
        profile,
        x="Cluster",
        y="Monetary",
        color="Cluster",
        text_auto=".2s",
        labels={
            "Cluster": "Customer Segment",
            "Monetary": "Average Revenue"
        }
    )

    fig.update_layout(showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("PCA Customer Segmentation")

    seg_plot = seg.copy()
    seg_plot["Cluster"] = seg_plot["Cluster"].astype(str)

    fig = px.scatter(
        seg_plot,
        x="PCA1",
        y="PCA2",
        color="Cluster",
        opacity=0.55
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Segment Profiles")
    st.dataframe(profile, use_container_width=True, hide_index=True)


# ==================================================
# PAGE 2: CUSTOMER RETENTION
# ==================================================

elif page == "Customer Retention":

    st.header("Customer Retention Analysis")

    retention_display = retention.set_index(retention.columns[0])

    retention_display = retention_display.apply(
        pd.to_numeric, errors="coerce"
    )

    st.subheader("Monthly Cohort Retention")

    fig = px.imshow(
        retention_display,
        color_continuous_scale="Blues",
        aspect="auto",
        zmin=0,
        zmax=100,
        labels={
            "x": "Months Since First Purchase",
            "y": "Acquisition Cohort",
            "color": "Retention (%)"
        }
    )

    fig.update_traces(hoverongaps=False)

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Blank cells represent unavailable future observation periods."
    )


# ==================================================
# PAGE 3: CHURN ANALYSIS
# ==================================================

elif page == "Churn Analysis":

    st.header("Predictive Churn Analysis")

    c1, c2, c3 = st.columns(3)

    c1.metric("Test Customers", f"{len(churn):,}")

    c2.metric(
        "Predicted Churn",
        f"{churn.Predicted_Churn.sum():,}"
    )

    c3.metric(
        "Average Churn Probability",
        f"{churn.Predicted_Churn_Probability.mean():.1%}"
    )

    st.divider()

    fig = px.histogram(
        churn,
        x="Predicted_Churn_Probability",
        color="Predicted_Churn",
        nbins=25,
        title="Distribution of Churn Probabilities"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Customer Predictions")

    st.dataframe(
        churn.sort_values(
            "Predicted_Churn_Probability",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# PAGE 4: SHAP EXPLAINABILITY
# ==================================================

elif page == "Churn Explainability":

    st.header("Explainable Churn Modelling")

    st.write(
        "Understanding the features influencing customer churn predictions."
    )

    shap_display = shap_data.sort_values(
        "Mean_Absolute_SHAP",
        ascending=True
    )

    fig = px.bar(
        shap_display,
        x="Mean_Absolute_SHAP",
        y="Feature",
        orientation="h",
        title="Global Feature Importance (SHAP)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Feature Importance")

    st.dataframe(
        shap_data.sort_values(
            "Mean_Absolute_SHAP",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "SHAP importance measures contribution to model predictions, "
        "not causal effects."
    )


# ==================================================
# PAGE 5: CUSTOMER LIFETIME VALUE
# ==================================================

elif page == "Customer Lifetime Value":

    st.header("Customer Lifetime Value Analysis")

    c1, c2, c3 = st.columns(3)

    c1.metric("Customers", f"{clv.CustomerID.nunique():,}")

    c2.metric(
        "Total Historical Revenue",
        f"{clv.Total_Revenue.sum():,.0f}"
    )

    c3.metric(
        "Average Customer Revenue",
        f"{clv.Total_Revenue.mean():,.2f}"
    )

    st.divider()

    st.subheader("Customer Value Distribution")

    value_summary = clv.groupby(
        "Value_Segment",
        observed=False
    ).agg(
        Customers=("CustomerID", "count"),
        Revenue=("Total_Revenue", "sum")
    ).reset_index()

    fig = px.bar(
        value_summary,
        x="Value_Segment",
        y="Revenue",
        color="Value_Segment",
        text_auto=".2s",
        title="Revenue Contribution by Customer Value Segment"
    )

    fig.update_layout(showlegend=False)

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Historical Customer Value")

    st.dataframe(
        clv.sort_values(
            "Total_Revenue",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Customer value represents historical revenue contribution, "
        "not a forecast of future lifetime value."
    )


# ==================================================
# PAGE 6: RETENTION STRATEGY
# ==================================================

elif page == "Retention Strategy":

    st.header("Customer Retention Strategy")

    st.write(
        "Combining customer historical value with predicted churn risk "
        "to identify retention priorities."
    )

    # Priority segment
    high_priority = strategy[
        (strategy["Value_Segment"] == "High Value") &
        (strategy["Risk_Category"] == "High Risk")
    ]

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "High-Value High-Risk Customers",
        f"{len(high_priority):,}"
    )

    c2.metric(
        "Average Historical Revenue",
        f"{high_priority.Historical_Revenue.mean():,.2f}"
        if len(high_priority) else "N/A"
    )

    c3.metric(
        "Average Churn Probability",
        f"{high_priority.Predicted_Churn_Probability.mean():.1%}"
        if len(high_priority) else "N/A"
    )

    st.divider()

    st.subheader("Retention Priority Distribution")

    fig = px.bar(
        priority,
        x="Retention_Priority",
        y="Customers",
        color="Retention_Priority",
        title="Customers Across Value and Risk Categories"
    )

    fig.update_layout(
        xaxis_tickangle=-40,
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Historical Revenue vs Churn Risk")

    fig = px.scatter(
        strategy,
        x="Historical_Revenue",
        y="Predicted_Churn_Probability",
        color="Retention_Priority",
        hover_data=["CustomerID"],
        title="Customer Value and Predicted Churn Risk"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Retention Priority Summary")

    st.dataframe(
        priority,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("High-Priority Customers")

    st.dataframe(
        high_priority.sort_values(
            "Predicted_Churn_Probability",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "Recommended focus: Prioritise high-value customers with high "
        "predicted churn risk for targeted retention outreach. "
        "These are analytical priorities, not proven intervention effects."
    )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "Customer Behavioural Segmentation & Predictive Analytics | "
    "Python | Scikit-learn | SHAP | Streamlit | Plotly"
)
