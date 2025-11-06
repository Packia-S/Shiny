# import plotly.express as px
# from pathlib import Path
# import pandas as pd
# from shiny import reactive
# from shiny.express import input, ui, render
# from shinywidgets import render_plotly

# ui.page_opts(title = "Sales Dashboard - video 1 to 5", fillable=True)

# ui.input_numeric("n", "Number of Items", 5, min = 0, max = 20)

# @reactive.calc
# def dat():
#     infile = Path(__file__).parent / "sales.csv"
#     df = pd.read_csv(infile)
#     df['order_date'] = pd.to_datetime(df["order_date"])
#     df["month"] = df["order_date"].dt.month_name()
#     return df

# @render_plotly
# def plot1():
#     df = dat()
#     top_sales = df.groupby('product')['quantity_ordered'].sum().nlargest(input.n()).reset_index()
#     return px.bar(top_sales, x = "product", y = "quantity_ordered")

# @render_plotly
# def sales_over_time():
#     df = dat()
#     # sales = df.groupby(["city", "month"])["quantity_ordered"].sum()
#     sales = df.groupby(["city", "month"])["quantity_ordered"].sum().reset_index()
#     sales_by_city = sales[sales['city'] == "Boston (MA)"]
#     fig = px.bar(sales_by_city, x = "month", y = "quantity_ordered")
#     return fig
#     # print(sales)

# with ui.card():
#     ui.card_header("sample sales data")   
#     @render.data_frame
#     def sample_sales_data():
#         return dat().head(100)
    
import plotly.express as px
from pathlib import Path
import pandas as pd
from shiny import reactive
from shiny.express import input, ui, render
from shinywidgets import render_plotly
import calendar

ui.page_opts(title = "Sales Dashboard - video 1 to 5", fillable=True)

ui.input_numeric("n", "Number of Items", 5, min = 0, max = 20)

@reactive.calc
def dat():
    infile = Path(__file__).parent / "sales.csv"
    df = pd.read_csv(infile)
    df['order_date'] = pd.to_datetime(df["order_date"])
    df["month"] = df["order_date"].dt.month_name()
    return df

@render_plotly
def plot1():
    df = dat()
    top_sales = df.groupby('product')['quantity_ordered'].sum().nlargest(input.n()).reset_index()
    return px.bar(top_sales, x = "product", y = "quantity_ordered")

@render_plotly
def sales_over_time():
    df = dat()
    # sales = df.groupby(["city", "month"])["quantity_ordered"].sum()
    sales = df.groupby(["city", "month"])["quantity_ordered"].sum().reset_index()
    sales_by_city = sales[sales['city'] == "Boston (MA)"]
    month_orders = calendar.month_name[1:]
    fig = px.bar(sales_by_city, x = "month", y = "quantity_ordered", category_orders = {"month":month_orders })
    return fig
    # print(sales)

with ui.card():
    ui.card_header("sample sales data")   
    @render.data_frame
    def sample_sales_data():
        return dat().head(100)
    
    