import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Flink Beer Market Analytics",
    layout="wide"
)


# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title(" Flink Beer Subscription & Inventory Analytics")

st.markdown(
    """
    This dashboard simulates a new beer brand market test.

    Analysis:
    - Price changes over 3 months
    - Pfand (German bottle deposit)
    - Customer price
    - Demand changes
    - Revenue performance
    """
)


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

PFAND = 0.25


PRICE_PER_MONTH = {

    1: 0.29,
    2: 0.49,
    3: 0.99

}


# --------------------------------------------------
# USER INPUT
# --------------------------------------------------

st.sidebar.header(" Sales Simulation")

st.sidebar.write(
    "Adjust monthly bottles sold:"
)


month1_sales = st.sidebar.slider(
    "Month 1 Bottles Sold",
    min_value=0,
    max_value=500,
    value=40
)


month2_sales = st.sidebar.slider(
    "Month 2 Bottles Sold",
    min_value=0,
    max_value=500,
    value=60
)


month3_sales = st.sidebar.slider(
    "Month 3 Bottles Sold",
    min_value=0,
    max_value=500,
    value=80
)



BOTTLES_SOLD = {

    1: month1_sales,
    2: month2_sales,
    3: month3_sales

}



# --------------------------------------------------
# FUNCTIONS
# --------------------------------------------------

def calculate_revenue(month):

    beer_price = PRICE_PER_MONTH[month]

    bottles = BOTTLES_SOLD[month]

    customer_price = beer_price + PFAND

    revenue = customer_price * bottles

    return revenue



def calculate_change(previous, current):

    change = current - previous


    if previous == 0:

        percentage = 0

    else:

        percentage = (change / previous) * 100


    return change, percentage



# --------------------------------------------------
# CREATE ANALYSIS DATA
# --------------------------------------------------

report = []


for month in PRICE_PER_MONTH:


    beer_price = PRICE_PER_MONTH[month]

    bottles = BOTTLES_SOLD[month]


    customer_price = (
        beer_price + PFAND
    )


    revenue = calculate_revenue(month)



    if month == 1:

        change = "-"


    else:

        difference, percentage = calculate_change(

            BOTTLES_SOLD[month-1],

            bottles

        )


        sign = "+" if difference >= 0 else ""


        change = (

            f"{sign}{difference} bottles "

            f"({sign}{percentage:.1f}%)"

        )



    report.append({

        "Month": f"Month {month}",

        "Beer Price (€)": beer_price,

        "Pfand (€)": PFAND,

        "Customer Price (€)": customer_price,

        "Bottles Sold": bottles,

        "Revenue (€)": revenue,

        "Change vs Previous": change

    })



df = pd.DataFrame(report)



# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------

total_bottles = df["Bottles Sold"].sum()


total_revenue = df["Revenue (€)"].sum()


total_pfand = (
    total_bottles * PFAND
)


average_price = (

    total_revenue / total_bottles

    if total_bottles > 0

    else 0

)



# --------------------------------------------------
# KPI DISPLAY
# --------------------------------------------------

st.subheader("Business KPIs")


col1, col2, col3, col4 = st.columns(4)



with col1:

    st.metric(

        "Total Bottles Sold",

        f"{total_bottles} pcs"

    )



with col2:

    st.metric(

        "Total Revenue",

        f"€{total_revenue:.2f}"

    )



with col3:

    st.metric(

        "Pfand Collected",

        f"€{total_pfand:.2f}"

    )



with col4:

    st.metric(

        "Average Revenue/Bottle",

        f"€{average_price:.2f}"

    )



st.divider()



# --------------------------------------------------
# DATA TABLE
# --------------------------------------------------

st.subheader(" Monthly Market Test Analysis")


display_df = df.copy()


for column in [

    "Beer Price (€)",

    "Pfand (€)",

    "Customer Price (€)",

    "Revenue (€)"

]:

    display_df[column] = (

        display_df[column]

        .map("€{:.2f}".format)

    )



st.dataframe(

    display_df,

    use_container_width=True,

    hide_index=True

)



st.divider()



# --------------------------------------------------
# CHARTS
# --------------------------------------------------

st.subheader(" Analytics Dashboard")


chart1, chart2 = st.columns(2)



# Demand chart

with chart1:

    st.write(
        "Bottle Demand Trend"
    )


    st.bar_chart(

        df,

        x="Month",

        y="Bottles Sold"

    )



# Revenue chart

with chart2:


    st.write(

        " Revenue Growth"

    )


    fig, ax = plt.subplots(

        figsize=(6,4)

    )


    ax.plot(

        df["Month"],

        df["Revenue (€)"],

        marker="o",

        linewidth=2

    )


    ax.set_xlabel(

        "Month"

    )


    ax.set_ylabel(

        "Revenue (€)"

    )


    ax.grid(True)



    for i, value in enumerate(

        df["Revenue (€)"]

    ):

        ax.annotate(

            f"€{value:.2f}",

            (

                df["Month"][i],

                value

            ),

            xytext=(0,10),

            textcoords="offset points",

            ha="center"

        )


    st.pyplot(fig)



# --------------------------------------------------
# BUSINESS INSIGHTS
# --------------------------------------------------

st.subheader("Business Insights")


best_month = df.loc[

    df["Revenue (€)"].idxmax(),

    "Month"

]


best_sales_month = df.loc[

    df["Bottles Sold"].idxmax(),

    "Month"

]



st.write(

    f"""
    **Key Findings:**

    - Highest revenue achieved in **{best_month}**
    - Highest demand occurred in **{best_sales_month}**
    - Total bottles sold: **{total_bottles}**
    - Total revenue including Pfand: **€{total_revenue:.2f}**
    - Pfand collected: **€{total_pfand:.2f}**
    - Price increased from €0.29 to €0.99 to measure customer demand response
    """
)

# streamlit run bottal.py