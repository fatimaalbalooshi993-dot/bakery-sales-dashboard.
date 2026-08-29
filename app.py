import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from io import StringIO

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Bakery Business Dashboard",
    page_icon="🥐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>
        .main {
            background-color: #faf7f2;
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        .title {
            font-size: 42px;
            font-weight: 700;
            margin-bottom: 5px;
        }

        .subtitle {
            font-size: 18px;
            margin-bottom: 25px;
        }

        .card {
            padding: 20px;
            border-radius: 12px;
            border: 1px solid #ddd;
            background-color: white;
            margin-bottom: 15px;
        }

        .insight {
            padding: 15px;
            border-radius: 10px;
            border: 1px solid #ddd;
            background-color: white;
            margin-bottom: 10px;
        }

        div[data-testid="stMetric"] {
            background-color: white;
            padding: 15px;
            border-radius: 12px;
            border: 1px solid #ddd;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# ============================================================
# SAMPLE DATA
# ============================================================

sample_csv = """Date,Order_ID,Customer,Product,Quantity,Price,Revenue
2026-01-01,ORD001,Customer 1,Croissant,25,3.50,87.50
2026-01-01,ORD002,Customer 2,Bread,40,2.50,100.00
2026-01-01,ORD003,Customer 3,Cake,8,18.00,144.00
2026-01-01,ORD004,Customer 4,Muffin,30,3.00,90.00
2026-01-02,ORD005,Customer 1,Croissant,32,3.50,112.00
2026-01-02,ORD006,Customer 5,Bread,45,2.50,112.50
2026-01-02,ORD007,Customer 6,Cake,10,18.00,180.00
2026-01-02,ORD008,Customer 2,Muffin,28,3.00,84.00
2026-01-03,ORD009,Customer 7,Croissant,38,3.50,133.00
2026-01-03,ORD010,Customer 3,Bread,50,2.50,125.00
2026-01-03,ORD011,Customer 8,Cake,7,18.00,126.00
2026-01-03,ORD012,Customer 4,Muffin,35,3.00,105.00
2026-01-04,ORD013,Customer 1,Croissant,42,3.50,147.00
2026-01-04,ORD014,Customer 9,Bread,48,2.50,120.00
2026-01-04,ORD015,Customer 5,Cake,12,18.00,216.00
2026-01-04,ORD016,Customer 10,Muffin,40,3.00,120.00
2026-01-05,ORD017,Customer 2,Croissant,35,3.50,122.50
2026-01-05,ORD018,Customer 6,Bread,55,2.50,137.50
2026-01-05,ORD019,Customer 3,Cake,9,18.00,162.00
2026-01-05,ORD020,Customer 7,Muffin,32,3.00,96.00
2026-01-06,ORD021,Customer 1,Croissant,45,3.50,157.50
2026-01-06,ORD022,Customer 8,Bread,52,2.50,130.00
2026-01-06,ORD023,Customer 5,Cake,11,18.00,198.00
2026-01-06,ORD024,Customer 9,Muffin,37,3.00,111.00
2026-01-07,ORD025,Customer 2,Croissant,50,3.50,175.00
2026-01-07,ORD026,Customer 4,Bread,60,2.50,150.00
2026-01-07,ORD027,Customer 6,Cake,13,18.00,234.00
2026-01-07,ORD028,Customer 10,Muffin,42,3.00,126.00
"""

# ============================================================
# LOAD SAMPLE DATA
# ============================================================

df = pd.read_csv(StringIO(sample_csv))
df["Date"] = pd.to_datetime(df["Date"])

# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.title("🥐 Bakery Analytics")
st.sidebar.caption("Professional Sales & Customer Dashboard")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Overview",
        "📊 Sales Dashboard",
        "👥 Customer Insights",
        "🧁 Product Analysis",
        "📈 Revenue Trends",
        "🥧 Sales Distribution",
        "💡 Business Insights"
    ]
)

st.sidebar.markdown("---")

# ============================================================
# CSV UPLOAD
# ============================================================

st.sidebar.subheader("📂 Upload Sales CSV")

uploaded_file = st.sidebar.file_uploader(
    "Choose a CSV file",
    type=["csv"]
)

required_columns = [
    "Date",
    "Product",
    "Quantity",
    "Price",
    "Revenue"
]

if uploaded_file is not None:

    try:
        uploaded_df = pd.read_csv(uploaded_file)

        missing_columns = [
            column
            for column in required_columns
            if column not in uploaded_df.columns
        ]

        if missing_columns:

            st.sidebar.error(
                "Missing columns: "
                + ", ".join(missing_columns)
            )

        else:

            df = uploaded_df.copy()

            df["Date"] = pd.to_datetime(
                df["Date"],
                errors="coerce"
            )

            df["Quantity"] = pd.to_numeric(
                df["Quantity"],
                errors="coerce"
            )

            df["Price"] = pd.to_numeric(
                df["Price"],
                errors="coerce"
            )

            df["Revenue"] = pd.to_numeric(
                df["Revenue"],
                errors="coerce"
            )

            df = df.dropna(
                subset=[
                    "Date",
                    "Product",
                    "Quantity",
                    "Price",
                    "Revenue"
                ]
            )

            if "Order_ID" not in df.columns:
                df["Order_ID"] = [
                    f"ORDER-{i + 1}"
                    for i in range(len(df))
                ]

            if "Customer" not in df.columns:
                df["Customer"] = "Unknown Customer"

            st.sidebar.success(
                "CSV loaded successfully!"
            )

    except Exception as error:

        st.sidebar.error(
            f"Could not read CSV: {error}"
        )

# ============================================================
# FILTERS
# ============================================================

st.sidebar.markdown("---")
st.sidebar.subheader("🔎 Filters")

min_date = df["Date"].min().date()
max_date = df["Date"].max().date()

date_range = st.sidebar.date_input(
    "Date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

products = sorted(
    df["Product"].dropna().unique()
)

selected_products = st.sidebar.multiselect(
    "Products",
    products,
    default=products
)

# ============================================================
# APPLY FILTERS
# ============================================================

filtered_df = df.copy()

if isinstance(date_range, tuple) and len(date_range) == 2:

    start_date = pd.Timestamp(date_range[0])
    end_date = pd.Timestamp(date_range[1])

    filtered_df = filtered_df[
        (filtered_df["Date"] >= start_date)
        & (filtered_df["Date"] <= end_date)
    ]

filtered_df = filtered_df[
    filtered_df["Product"].isin(selected_products)
]

# ============================================================
# EMPTY DATA CHECK
# ============================================================

if filtered_df.empty:

    st.warning(
        "No sales data matches the selected filters."
    )

    st.stop()

# ============================================================
# MAIN CALCULATIONS
# ============================================================

total_revenue = filtered_df["Revenue"].sum()

total_quantity = filtered_df["Quantity"].sum()

total_orders = filtered_df["Order_ID"].nunique()

total_customers = filtered_df["Customer"].nunique()

average_order_value = (
    total_revenue / total_orders
    if total_orders > 0
    else 0
)

product_summary = (
    filtered_df
    .groupby("Product")
    .agg(
        Quantity_Sold=("Quantity", "sum"),
        Revenue=("Revenue", "sum"),
        Orders=("Order_ID", "nunique")
    )
    .sort_values(
        "Quantity_Sold",
        ascending=False
    )
)

best_product = product_summary.index[0]

least_product = product_summary.index[-1]

best_revenue_product = (
    product_summary["Revenue"].idxmax()
)

daily_revenue = (
    filtered_df
    .groupby("Date")["Revenue"]
    .sum()
    .sort_index()
)

# ============================================================
# OVERVIEW
# ============================================================

if page == "🏠 Overview":

    st.markdown(
        '<div class="title">🥐 Bakery Business Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Sales, customer and order intelligence'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.metric(
            "Total Revenue",
            f"${total_revenue:,.2f}"
        )

    with col2:
        st.metric(
            "Orders",
            f"{total_orders:,}"
        )

    with col3:
        st.metric(
            "Customers",
            f"{total_customers:,}"
        )

    with col4:
        st.metric(
            "Items Sold",
            f"{total_quantity:,}"
        )

    with col5:
        st.metric(
            "Avg. Order Value",
            f"${average_order_value:,.2f}"
        )

    st.markdown("---")

    left, right = st.columns(2)

    with left:

        st.subheader("📦 Product Performance")

        product_chart = (
            filtered_df
            .groupby("Product")["Quantity"]
            .sum()
            .sort_values(ascending=False)
        )

        st.bar_chart(product_chart)

    with right:

        st.subheader("💰 Revenue Trend")

        st.line_chart(daily_revenue)

    st.markdown("---")

    st.subheader("🏆 Quick Business Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.success(
            f"Best-selling product: **{best_product}**"
        )

    with col2:
        st.info(
            f"Top revenue product: **{best_revenue_product}**"
        )

    with col3:
        st.warning(
            f"Lowest sales product: **{least_product}**"
        )

# ============================================================
# SALES DASHBOARD
# ============================================================

elif page == "📊 Sales Dashboard":

    st.title("📊 Sales Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Revenue",
            f"${total_revenue:,.2f}"
        )

    with col2:
        st.metric(
            "Orders",
            f"{total_orders:,}"
        )

    with col3:
        st.metric(
            "Items Sold",
            f"{total_quantity:,}"
        )

    with col4:
        st.metric(
            "Average Order",
            f"${average_order_value:,.2f}"
        )

    st.markdown("---")

    st.subheader("Sales by Product")

    sales_by_product = (
        filtered_df
        .groupby("Product")["Quantity"]
        .sum()
        .sort_values(ascending=False)
    )

    st.bar_chart(sales_by_product)

    st.subheader("Sales Records")

    display_df = filtered_df.copy()

    display_df["Date"] = (
        display_df["Date"]
        .dt.strftime("%Y-%m-%d")
    )

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )

# ============================================================
# CUSTOMER INSIGHTS
# ============================================================

elif page == "👥 Customer Insights":

    st.title("👥 Customer & Order Insights")

    customer_summary = (
        filtered_df
        .groupby("Customer")
        .agg(
            Orders=("Order_ID", "nunique"),
            Items=("Quantity", "sum"),
            Revenue=("Revenue", "sum")
        )
        .sort_values(
            "Revenue",
            ascending=False
        )
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        top_customer = (
            customer_summary["Revenue"].idxmax()
        )

        st.metric(
            "Top Customer",
            top_customer
        )

    with col2:

        top_customer_revenue = (
            customer_summary["Revenue"].max()
        )

        st.metric(
            "Top Customer Revenue",
            f"${top_customer_revenue:,.2f}"
        )

    with col3:

        repeat_customers = (
            customer_summary["Orders"] > 1
        ).sum()

        st.metric(
            "Repeat Customers",
            f"{repeat_customers:,}"
        )

    st.markdown("---")

    st.subheader("💰 Customer Revenue")

    st.bar_chart(
        customer_summary["Revenue"].head(10)
    )

    st.subheader("👤 Customer Performance")

    st.dataframe(
        customer_summary,
        use_container_width=True
    )

    st.subheader("📦 Order Insights")

    order_summary = (
        filtered_df
        .groupby("Order_ID")
        .agg(
            Customer=("Customer", "first"),
            Date=("Date", "first"),
            Items=("Quantity", "sum"),
            Revenue=("Revenue", "sum")
        )
        .sort_values(
            "Revenue",
            ascending=False
        )
    )

    st.dataframe(
        order_summary,
        use_container_width=True
    )

# ============================================================
# PRODUCT ANALYSIS
# ============================================================

elif page == "🧁 Product Analysis":

    st.title("🧁 Product Analysis")

    st.subheader("Product Performance")

    st.dataframe(
        product_summary,
        use_container_width=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.success(
            f"🏆 Best-selling: **{best_product}**"
        )

    with col2:
        st.warning(
            f"📉 Least-selling: **{least_product}**"
        )

    st.markdown("---")

    st.subheader("Quantity Sold by Product")

    fig, ax = plt.subplots()

    ax.bar(
        product_summary.index,
        product_summary["Quantity_Sold"]
    )

    ax.set_xlabel("Product")
    ax.set_ylabel("Quantity Sold")
    ax.set_title("Product Sales Performance")

    plt.xticks(rotation=30)

    st.pyplot(fig)

# ============================================================
# REVENUE TRENDS
# ============================================================

elif page == "📈 Revenue Trends":

    st.title("📈 Revenue Trends")

    st.subheader("Daily Revenue")

    st.line_chart(daily_revenue)

    highest_day = daily_revenue.idxmax()
    highest_revenue = daily_revenue.max()

    lowest_day = daily_revenue.idxmin()
    lowest_revenue = daily_revenue.min()

    col1, col2 = st.columns(2)

    with col1:

        st.success(
            f"💰 Highest revenue day: "
            f"**{highest_day.strftime('%Y-%m-%d')}** "
            f"(${highest_revenue:,.2f})"
        )

    with col2:

        st.warning(
            f"📉 Lowest revenue day: "
            f"**{lowest_day.strftime('%Y-%m-%d')}** "
            f"(${lowest_revenue:,.2f})"
        )

    st.subheader("Revenue Table")

    revenue_table = daily_revenue.reset_index()

    revenue_table.columns = [
        "Date",
        "Revenue"
    ]

    st.dataframe(
        revenue_table,
        use_container_width=True,
        hide_index=True
    )

# ============================================================
# SALES DISTRIBUTION
# ============================================================

elif page == "🥧 Sales Distribution":

    st.title("🥧 Sales Distribution")

    product_sales = (
        filtered_df
        .groupby("Product")["Quantity"]
        .sum()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots()

    ax.pie(
        product_sales.values,
        labels=product_sales.index,
        autopct="%1.1f%%"
    )

    ax.set_title("Product Sales Distribution")

    st.pyplot(fig)

    st.subheader("Distribution Table")

    distribution = product_sales.reset_index()

    distribution.columns = [
        "Product",
        "Quantity Sold"
    ]

    distribution["Percentage"] = (
        distribution["Quantity Sold"]
        / distribution["Quantity Sold"].sum()
        * 100
    ).round(2)

    st.dataframe(
        distribution,
        use_container_width=True,
        hide_index=True
    )

# ============================================================
# BUSINESS INSIGHTS
# ============================================================

elif page == "💡 Business Insights":

    st.title("💡 Business Insights")

    highest_day = daily_revenue.idxmax()

    st.markdown(
        f"""
        <div class="insight">
        🏆 <b>Best-selling product:</b> {best_product}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="insight">
        📉 <b>Least-selling product:</b> {least_product}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="insight">
        💰 <b>Highest revenue product:</b>
        {best_revenue_product}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="insight">
        📅 <b>Highest revenue day:</b>
        {highest_day.strftime("%Y-%m-%d")}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="insight">
        👥 <b>Total customers:</b> {total_customers}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="insight">
        🧾 <b>Total orders:</b> {total_orders}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="insight">
        💵 <b>Total revenue:</b> ${total_revenue:,.2f}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.subheader("🎯 Decision Support")

    st.write(
        f"• Keep sufficient stock of **{best_product}**, "
        "because it has the highest sales quantity."
    )

    st.write(
        f"• Consider promotions or improved placement "
        f"for **{least_product}**."
    )

    st.write(
        "• Focus customer-retention efforts on repeat "
        "and high-value customers."
    )

    st.write(
        "• Use daily revenue trends to identify stronger "
        "sales periods for inventory planning."
    )

    st.info(
        "These recommendations are generated from "
        "the currently loaded sales data."
    )

# ============================================================
# FOOTER
# ============================================================

st.sidebar.markdown("---")

st.sidebar.caption(
    "🥐 Bakery Business Dashboard"
)

st.sidebar.caption(
    "Built with Streamlit + Pandas + Matplotlib"
)
