# ============================================================
# AI-BASED CUSTOMER CHURN PREDICTION AND RETENTION OPTIMIZATION
# Business Decision Support Framework
# ============================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Customer Churn Analytics",
    page_icon="📊",
    layout="wide"
)

# ============================================================
# 2. FILE PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR.parent / "data" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"

OPTIMIZED_PATH = (
    BASE_DIR.parent / "data" / "optimized_retention_customers.csv"
)

# ============================================================
# 3. LOAD DATA
# ============================================================

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)

    # Convert TotalCharges into numeric values
    data["TotalCharges"] = pd.to_numeric(
        data["TotalCharges"],
        errors="coerce"
    )

    data["MonthlyCharges"] = pd.to_numeric(
        data["MonthlyCharges"],
        errors="coerce"
    )

    data["tenure"] = pd.to_numeric(
        data["tenure"],
        errors="coerce"
    )

    data = data.dropna(
        subset=["MonthlyCharges", "tenure"]
    )

    return data


@st.cache_data
def load_optimized_data():
    if OPTIMIZED_PATH.exists():
        return pd.read_csv(OPTIMIZED_PATH)

    return pd.DataFrame()


df = load_data()
optimized_df = load_optimized_data()

# ============================================================
# 4. BASIC CALCULATIONS
# ============================================================

total_customers = len(df)

churned_customers = (
    df["Churn"].astype(str).str.strip() == "Yes"
).sum()

retained_customers = total_customers - churned_customers

churn_rate = (
    churned_customers / total_customers
) * 100

retention_rate = 100 - churn_rate

# Estimated 12-month revenue
df["Estimated_12M_Value"] = (
    df["MonthlyCharges"] * 12
)

total_estimated_value = (
    df["Estimated_12M_Value"].sum()
)

average_12m_value = (
    df["Estimated_12M_Value"].mean()
)

# ============================================================
# 5. SIDEBAR
# ============================================================

st.sidebar.title("📊 Customer Analytics")

st.sidebar.write(
    "AI-Based Customer Churn Prediction and "
    "Retention Budget Optimization"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "Dashboard Sections",
    [
        "Customer Churn Overview",
        "Customer Value Analysis",
        "Retention Budget Optimization",
        "What-if Scenario Analysis",
        "Decision Support & Recommendations",
        "Research Findings & Conclusion"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Data Source: IBM Telco Customer Churn Dataset"
)

# ============================================================
# 6. CUSTOMER CHURN OVERVIEW
# ============================================================

if page == "Customer Churn Overview":

    st.title("Customer Churn Overview")

    st.subheader(
        "Customer Retention and Churn Performance"
    )

    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Customers",
        f"{total_customers:,}"
    )

    col2.metric(
        "Churned Customers",
        f"{churned_customers:,}"
    )

    col3.metric(
        "Retained Customers",
        f"{retained_customers:,}"
    )

    col4.metric(
        "Churn Rate",
        f"{churn_rate:.2f}%"
    )

    st.divider()

    # Churn distribution
    st.subheader("Customer Churn Distribution")

    churn_data = (
        df["Churn"]
        .value_counts()
        .reset_index()
    )

    churn_data.columns = [
        "Churn Status",
        "Customers"
    ]

    fig = px.pie(
        churn_data,
        names="Churn Status",
        values="Customers",
        hole=0.55,
        color="Churn Status",
        color_discrete_map={
            "Yes": "#E45756",
            "No": "#2A9D8F"
        }
    )

    fig.update_layout(
        height=400,
        legend_title="Churn Status"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # Churn by contract
    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Churn by Contract Type")

        contract_data = (
            df.groupby(
                ["Contract", "Churn"]
            )
            .size()
            .reset_index(name="Customers")
        )

        fig = px.bar(
            contract_data,
            x="Contract",
            y="Customers",
            color="Churn",
            barmode="group",
            color_discrete_map={
                "Yes": "#E45756",
                "No": "#2A9D8F"
            }
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.subheader("Churn by Internet Service")

        internet_data = (
            df.groupby(
                ["InternetService", "Churn"]
            )
            .size()
            .reset_index(name="Customers")
        )

        fig = px.bar(
            internet_data,
            x="InternetService",
            y="Customers",
            color="Churn",
            barmode="group",
            color_discrete_map={
                "Yes": "#E45756",
                "No": "#2A9D8F"
            }
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    # Churn by payment method
    st.subheader("Churn by Payment Method")

    payment_data = (
        df.groupby(
            ["PaymentMethod", "Churn"]
        )
        .size()
        .reset_index(name="Customers")
    )

    fig = px.bar(
        payment_data,
        x="PaymentMethod",
        y="Customers",
        color="Churn",
        barmode="group",
        text="Customers",
        color_discrete_map={
            "Yes": "#E45756",
            "No": "#2A9D8F"
        }
    )

    fig.update_layout(
        xaxis_title="Payment Method",
        yaxis_title="Number of Customers",
        legend_title="Churn Status",
        xaxis_tickangle=-20
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Calculate churn rate by payment method
    payment_rate = (
        df.groupby("PaymentMethod")
        .agg(
            Total_Customers=("Churn", "count"),
            Churned_Customers=(
                "Churn",
                lambda x: (x == "Yes").sum()
            )
        )
        .reset_index()
    )

    payment_rate["Churn_Rate"] = (
        payment_rate["Churned_Customers"]
        / payment_rate["Total_Customers"]
    ) * 100

    st.subheader("Payment Method Churn Rate")

    fig = px.bar(
        payment_rate.sort_values(
            "Churn_Rate",
            ascending=False
        ),
        x="PaymentMethod",
        y="Churn_Rate",
        text=payment_rate.sort_values(
            "Churn_Rate",
            ascending=False
        )["Churn_Rate"].round(2),
        color="Churn_Rate",
        color_continuous_scale="Reds"
    )

    fig.update_layout(
        xaxis_title="Payment Method",
        yaxis_title="Churn Rate (%)",
        xaxis_tickangle=-20
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.caption(
        "Churn rate is calculated as churned customers "
        "divided by total customers in each payment method."
    )

    st.divider()

    # Monthly charges
    st.subheader("Monthly Charges by Churn Status")

    fig = px.histogram(
        df,
        x="MonthlyCharges",
        color="Churn",
        barmode="overlay",
        opacity=0.65,
        color_discrete_map={
            "Yes": "#E45756",
            "No": "#2A9D8F"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # Dataset preview
    st.subheader("Customer Dataset Preview")

    st.dataframe(
        df.head(20),
        use_container_width=True
    )


# ============================================================
# 7. CUSTOMER VALUE ANALYSIS
# ============================================================

elif page == "Customer Value Analysis":

    st.title("Customer Value Analysis")

    st.subheader(
        "Estimated 12-Month Customer Revenue"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Customers Analyzed",
        f"{total_customers:,}"
    )

    col2.metric(
        "Average 12-Month Value",
        f"{average_12m_value:,.2f}"
    )

    col3.metric(
        "Total Estimated Value",
        f"{total_estimated_value:,.2f}"
    )

    st.caption(
        "Estimated 12-month value is calculated as "
        "Monthly Charges multiplied by 12. "
        "It is a revenue estimate, not actual lifetime value."
    )

    st.divider()

    # Customer value segmentation
    df["Customer_Segment"] = pd.qcut(
        df["Estimated_12M_Value"],
        q=3,
        labels=[
            "Low Value",
            "Medium Value",
            "High Value"
        ],
        duplicates="drop"
    )

    segment_data = (
        df["Customer_Segment"]
        .value_counts()
        .reset_index()
    )

    segment_data.columns = [
        "Customer Segment",
        "Customers"
    ]

    st.subheader("Customer Value Segmentation")

    fig = px.bar(
        segment_data,
        x="Customer Segment",
        y="Customers",
        color="Customer Segment",
        text="Customers",
        color_discrete_sequence=[
            "#A7C7E7",
            "#4F81BD",
            "#193B63"
        ]
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # Churn rate by value segment
    st.subheader("Churn Rate by Customer Value Segment")

    segment_churn = (
        df.groupby("Customer_Segment", observed=False)
        .agg(
            Total_Customers=("Churn", "count"),
            Churned_Customers=(
                "Churn",
                lambda x: (x == "Yes").sum()
            )
        )
        .reset_index()
    )

    segment_churn["Churn_Rate"] = (
        segment_churn["Churned_Customers"]
        / segment_churn["Total_Customers"]
    ) * 100

    fig = px.bar(
        segment_churn,
        x="Customer_Segment",
        y="Churn_Rate",
        text=segment_churn["Churn_Rate"].round(2),
        color="Churn_Rate",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.dataframe(
        segment_churn,
        use_container_width=True
    )

    st.divider()

    st.subheader("Customer Value Data")

    st.dataframe(
        df[
            [
                "customerID",
                "MonthlyCharges",
                "Estimated_12M_Value",
                "Customer_Segment",
                "Churn"
            ]
        ].head(30),
        use_container_width=True
    )


# ============================================================
# 8. RETENTION BUDGET OPTIMIZATION
# ============================================================

elif page == "Retention Budget Optimization":

    st.title("Retention Budget Optimization")

    st.subheader("Optimized Customer Selection")

    if optimized_df.empty:

        st.warning(
            "Optimized customer file was not found. "
            "Please check data/optimized_retention_customers.csv"
        )

    else:

        # Budget information
        default_cost = 50
        default_budget = 10000

        selected_count = len(optimized_df)

        budget_used = (
            selected_count * default_cost
        )

        revenue_risk = 0

        if "CLV_Revenue_At_Risk" in optimized_df.columns:

            revenue_risk = (
                optimized_df["CLV_Revenue_At_Risk"].sum()
            )

        elif "Expected_Revenue_At_Risk" in optimized_df.columns:

            revenue_risk = (
                optimized_df["Expected_Revenue_At_Risk"].sum()
            )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Customers Selected",
            f"{selected_count:,}"
        )

        col2.metric(
            "Total Budget",
            f"{default_budget:,.0f}"
        )

        col3.metric(
            "Budget Used",
            f"{budget_used:,.0f}"
        )

        col4.metric(
            "Remaining Budget",
            f"{max(default_budget - budget_used, 0):,.0f}"
        )

        st.divider()

        st.subheader(
            "Estimated 12-Month Revenue at Risk"
        )

        st.metric(
            "Revenue at Risk",
            f"{revenue_risk:,.2f}"
        )

        st.caption(
            "Revenue at risk is an estimate of potential "
            "revenue exposure, not actual revenue saved."
        )

        st.divider()

        # Risk level distribution
        if "Risk_Level" in optimized_df.columns:

            st.subheader(
                "Selected Customers by Risk Level"
            )

            risk_data = (
                optimized_df["Risk_Level"]
                .value_counts()
                .reset_index()
            )

            risk_data.columns = [
                "Risk Level",
                "Customers"
            ]

            fig = px.bar(
                risk_data,
                x="Risk Level",
                y="Customers",
                color="Risk Level",
                text="Customers",
                color_discrete_map={
                    "High": "#E45756",
                    "Medium": "#F4A261",
                    "Low": "#2A9D8F"
                }
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.divider()

        st.subheader("Optimized Customer List")

        st.dataframe(
            optimized_df.head(50),
            use_container_width=True
        )

        st.download_button(
            label="Download Optimized Customer List",
            data=optimized_df.to_csv(index=False),
            file_name="optimized_retention_customers.csv",
            mime="text/csv"
        )


# ============================================================
# 9. WHAT-IF SCENARIO ANALYSIS
# ============================================================

elif page == "What-if Scenario Analysis":

    st.title("What-if Scenario Analysis")

    st.subheader(
        "Explore Different Retention Budget Scenarios"
    )

    st.write(
        "Change the budget and assumed offer effectiveness "
        "to explore possible retention scenarios."
    )

    if optimized_df.empty:

        st.warning(
            "Optimized customer file is required for this analysis."
        )

    else:

        # Select the revenue risk column
        if "CLV_Revenue_At_Risk" in optimized_df.columns:

            risk_column = "CLV_Revenue_At_Risk"

        elif "Expected_Revenue_At_Risk" in optimized_df.columns:

            risk_column = "Expected_Revenue_At_Risk"

        else:

            risk_column = None

        if risk_column is not None:

            total_risk = optimized_df[risk_column].sum()

            col1, col2 = st.columns(2)

            with col1:

                budget = st.slider(
                    "Retention Budget",
                    min_value=1000,
                    max_value=30000,
                    value=10000,
                    step=1000
                )

            with col2:

                cost = st.number_input(
                    "Cost per Customer",
                    min_value=1,
                    max_value=500,
                    value=50
                )

            effectiveness = st.slider(
                "Assumed Offer Effectiveness (%)",
                min_value=5,
                max_value=100,
                value=30,
                step=5
            )

            customers_affordable = int(
                budget / cost
            )

            customers_selected = min(
                customers_affordable,
                len(optimized_df)
            )

            scenario_customers = (
                optimized_df
                .sort_values(
                    by=risk_column,
                    ascending=False
                )
                .head(customers_selected)
            )

            selected_risk = (
                scenario_customers[risk_column].sum()
            )

            estimated_revenue_retained = (
                selected_risk * effectiveness / 100
            )

            total_cost = (
                customers_selected * cost
            )

            net_scenario_value = (
                estimated_revenue_retained - total_cost
            )

            st.divider()

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Customers Affordable",
                f"{customers_selected:,}"
            )

            col2.metric(
                "Estimated Offer Cost",
                f"{total_cost:,.2f}"
            )

            col3.metric(
                "Estimated Revenue Retained",
                f"{estimated_revenue_retained:,.2f}"
            )

            st.metric(
                "Illustrative Net Scenario Value",
                f"{net_scenario_value:,.2f}"
            )

            st.caption(
                "This is a hypothetical simulation. "
                "Offer effectiveness is an assumption, not "
                "an observed result from the IBM dataset."
            )

            st.divider()

            # Scenario comparison
            st.subheader(
                "Offer Effectiveness Comparison"
            )

            scenario_rows = []

            for rate in [10, 20, 30, 40, 50, 60, 70, 80]:

                retained = (
                    selected_risk * rate / 100
                )

                net_value = retained - total_cost

                scenario_rows.append({
                    "Effectiveness (%)": rate,
                    "Estimated Revenue Retained": retained,
                    "Estimated Net Value": net_value
                })

            scenario_df = pd.DataFrame(
                scenario_rows
            )

            fig = px.line(
                scenario_df,
                x="Effectiveness (%)",
                y="Estimated Net Value",
                markers=True,
                title="Estimated Net Value under Different Assumptions"
            )

            fig.add_hline(
                y=0,
                line_dash="dash",
                line_color="red"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.dataframe(
                scenario_df.round(2),
                use_container_width=True
            )

        else:

            st.warning(
                "Revenue risk column was not found in the optimized file."
            )


# ============================================================
# 10. DECISION SUPPORT AND RECOMMENDATIONS
# ============================================================

elif page == "Decision Support & Recommendations":

    st.title("Decision Support and Recommendations")

    st.subheader(
        "Turning Customer Analytics into Business Decisions"
    )

    st.write(
        "The following recommendations use customer churn "
        "patterns and estimated customer value from the dataset."
    )

    st.divider()

    # Churn rate by contract
    contract_churn = (
        df.groupby("Contract")
        .agg(
            Total_Customers=("Churn", "count"),
            Churned_Customers=(
                "Churn",
                lambda x: (x == "Yes").sum()
            )
        )
        .reset_index()
    )

    contract_churn["Churn_Rate"] = (
        contract_churn["Churned_Customers"]
        / contract_churn["Total_Customers"]
    ) * 100

    highest_contract = contract_churn.loc[
        contract_churn["Churn_Rate"].idxmax()
    ]

    # Churn rate by payment method
    payment_churn = (
        df.groupby("PaymentMethod")
        .agg(
            Total_Customers=("Churn", "count"),
            Churned_Customers=(
                "Churn",
                lambda x: (x == "Yes").sum()
            )
        )
        .reset_index()
    )

    payment_churn["Churn_Rate"] = (
        payment_churn["Churned_Customers"]
        / payment_churn["Total_Customers"]
    ) * 100

    highest_payment = payment_churn.loc[
        payment_churn["Churn_Rate"].idxmax()
    ]

    # Churn rate by internet service
    internet_churn = (
        df.groupby("InternetService")
        .agg(
            Total_Customers=("Churn", "count"),
            Churned_Customers=(
                "Churn",
                lambda x: (x == "Yes").sum()
            )
        )
        .reset_index()
    )

    internet_churn["Churn_Rate"] = (
        internet_churn["Churned_Customers"]
        / internet_churn["Total_Customers"]
    ) * 100

    highest_internet = internet_churn.loc[
        internet_churn["Churn_Rate"].idxmax()
    ]

    # Display findings
    st.subheader("Key Findings")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Overall Churn Rate",
            f"{churn_rate:.2f}%"
        )

        st.metric(
            "Highest Churn Contract",
            str(highest_contract["Contract"])
        )

        st.metric(
            "Contract Churn Rate",
            f"{highest_contract['Churn_Rate']:.2f}%"
        )

    with col2:

        st.metric(
            "Highest Churn Payment Method",
            str(highest_payment["PaymentMethod"])
        )

        st.metric(
            "Payment Method Churn Rate",
            f"{highest_payment['Churn_Rate']:.2f}%"
        )

        st.metric(
            "Highest Churn Internet Service",
            str(highest_internet["InternetService"])
        )

    st.divider()

    # Recommendations
    st.subheader("Management Recommendations")

    st.markdown(
        f"""
        **1. Contract Strategy**

        The {highest_contract['Contract']} contract has the
        highest observed churn rate ({highest_contract['Churn_Rate']:.2f}%).
        Management should review contract renewal options and
        consider suitable loyalty incentives.

        **2. Payment Method Strategy**

        Customers using {highest_payment['PaymentMethod']}
        have the highest observed payment-method churn rate
        ({highest_payment['Churn_Rate']:.2f}%).
        Management should investigate payment experience,
        billing issues and customer preferences.

        **3. Internet Service Strategy**

        The {highest_internet['InternetService']} customer group
        has the highest observed churn rate among internet
        service categories. Management should review service
        quality and customer complaints in this group.

        **4. Customer Value Strategy**

        Prioritize customers who combine high churn probability
        with high estimated 12-month revenue value. Use lower-cost
        retention approaches for customers with lower estimated value.

        **5. Retention Budget Strategy**

        Use the optimized customer list to allocate the available
        retention budget to customers with the highest estimated
        revenue exposure.
        """
    )

    st.divider()

    st.subheader("Customer Decision Framework")

    decision_data = pd.DataFrame({
        "Customer Risk": [
            "High",
            "High",
            "Low",
            "Low"
        ],
        "Customer Value": [
            "High",
            "Low",
            "High",
            "Low"
        ],
        "Recommended Action": [
            "Priority retention offer",
            "Low-cost retention strategy",
            "Loyalty and service improvement",
            "Continue monitoring"
        ]
    })

    st.dataframe(
        decision_data,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "These recommendations identify areas for management "
        "attention. They do not prove that a particular action "
        "will cause churn to decrease."
    )


# ============================================================
# 11. RESEARCH FINDINGS AND CONCLUSION
# ============================================================

elif page == "Research Findings & Conclusion":

    st.title("Research Findings and Conclusion")

    st.subheader("1. Customer Churn Findings")

    st.markdown(
        f"""
        - The dataset contains **{total_customers:,} customers**.
        - **{churned_customers:,} customers** are recorded as churned.
        - The overall churn rate is **{churn_rate:.2f}%**.
        - **{retained_customers:,} customers** are recorded as retained.
        """
    )

    st.divider()

    st.subheader("2. Customer Value Findings")

    st.markdown(
        f"""
        - Average estimated 12-month customer revenue:
          **{average_12m_value:,.2f}**
        - Total estimated 12-month customer revenue:
          **{total_estimated_value:,.2f}**
        - Customer value was estimated using monthly charges
          multiplied by 12.
        """
    )

    st.caption(
        "This measure is an estimated 12-month revenue proxy, "
        "not a true lifetime value calculation."
    )

    st.divider()

    st.subheader("3. Retention Budget Findings")

    if not optimized_df.empty:

        st.markdown(
            f"""
            - Customers in the optimized list:
              **{len(optimized_df):,}**
            - Assumed retention budget:
              **10,000**
            - Assumed cost per customer:
              **50**
            """
        )

        if "CLV_Revenue_At_Risk" in optimized_df.columns:

            st.markdown(
                f"""
                - Estimated 12-month revenue at risk among
                  selected customers:
                  **{optimized_df['CLV_Revenue_At_Risk'].sum():,.2f}**
                """
            )

    else:

        st.write(
            "The optimized customer list is not available."
        )

    st.divider()

    st.subheader("4. Research Contributions")

    st.markdown(
        """
        - Developed a customer churn analysis using machine learning.
        - Analyzed customer value using estimated 12-month revenue.
        - Created a customer prioritization approach for limited
          retention budgets.
        - Evaluated hypothetical retention offer scenarios.
        - Developed a business decision support dashboard.
        """
    )

    st.divider()

    st.subheader("5. Management Recommendations")

    st.markdown(
        """
        - Monitor customer groups with higher churn rates.
        - Prioritize high-risk customers with higher estimated value.
        - Allocate retention resources based on customer priority.
        - Review payment methods and contract types associated
          with higher churn.
        - Use actual campaign data in future studies to evaluate
          the real effectiveness of retention offers.
        """
    )

    st.divider()

    st.subheader("6. Research Limitations")

    st.markdown(
        """
        - The analysis uses a historical IBM Telco dataset.
        - The dataset does not contain actual retention offer records.
        - Offer effectiveness is based on hypothetical assumptions.
        - Estimated 12-month revenue is not actual lifetime value.
        - The results should be validated using real business
          and retention campaign data.
        """
    )

    st.divider()

    st.subheader("7. Conclusion")

    st.write(
        "This project combines customer churn prediction, "
        "customer value analysis and retention budget optimization "
        "to support business decision-making. The framework helps "
        "management identify customers requiring attention and "
        "prioritize limited retention resources using data-driven "
        "analysis."
    )

    st.success(
        "Project: AI-Based Customer Churn Prediction and "
        "Retention Budget Optimization: A Business Decision "
        "Support Framework"
    )


# ============================================================
# 12. FOOTER
# ============================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:gray;">

    **AI-Based Customer Churn Prediction and Retention Budget Optimization**

    A Business Decision Support Framework

    </div>
    """,
    unsafe_allow_html=True
)
