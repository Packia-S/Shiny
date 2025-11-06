# import plotly.express as px
# from pathlib import Path
# import pandas as pd
# from shiny import reactive
# from shiny.express import input, ui, render
# from shinywidgets import render_plotly
# import calendar

# ui.page_opts(title="Sales Dashboard - video 3 to 5", fillable = False)


# @reactive.calc
# def dat():
#     infile = Path(__file__).parent / "sales.csv"
#     df = pd.read_csv(infile)
#     df["order_date"] = pd.to_datetime(df["order_date"])
#     df["month"] = df["order_date"].dt.month_name()
#     return df


# with ui.card(): 
#     ui.card_header("Sales by City 2023")
    
#     with ui.layout_sidebar():
#         with ui.sidebar(bg = "#9B4545", open = "closed"):
            
#             ui.input_selectize(
#                 "city",
#                 "Select a city:",
#                 [
#                     "Dallas (TX)",
#                     "Boston (MA)",
#                     "Los Angeles (CA)",
#                     "San Francisco (CA)",
#                     "Seattle (WA)",
#                     "Atlanta (GA)",
#                     "New York City (NY)",
#                     "Portland (OR)",
#                     "Austin (TX)",
#                     "Portland (ME)",
#                 ],
#                 # multiple = True,
#                 multiple=False,
#                 selected = "Boston (MA)"
#             )


#         @render_plotly
#         def sales_over_time():
#             df = dat()
#             # print(list(df.city.unique()))
#             sales = df.groupby(["city", "month"])["quantity_ordered"].sum().reset_index()
#             # sales_by_city = sales[sales["city"].isin(input.city())]
#             sales_by_city = sales[sales["city"] == input.city()]
#             month_orders = calendar.month_name[1:]
#             fig = px.bar(
#                 sales_by_city,
#                 x="month",
#                 y="quantity_ordered",
#                 title = f"Sales over Time -- {input.city()}",
#                 category_orders = {"month": month_orders},
#             )
#             return fig
        
# with ui.card():            
#     ui.input_numeric("n", "Number of Items", 5, min=0, max=20)

#     @render_plotly
#     def plot1():
#         df = dat()
#         top_sales = df.groupby('product')['quantity_ordered'].sum().nlargest(input.n()).reset_index()
#         fig = px.bar(top_sales, x = "product", y = "quantity_ordered")
#         return fig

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

ui.page_opts(title="Sales Dashboard - video 3 to 5", fillable = False)


@reactive.calc
def dat():
    infile = Path(__file__).parent / "sales.csv"
    df = pd.read_csv(infile)
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["month"] = df["order_date"].dt.month_name()
    return df


with ui.card(): 
    ui.card_header("Sales by City 2023")
    
    with ui.layout_sidebar():
        with ui.sidebar(bg = "#9B4545", open = "closed"):
            
            ui.input_selectize(
                "city",
                "Select a city:",
                [
                    "Dallas (TX)",
                    "Boston (MA)",
                    "Los Angeles (CA)",
                    "San Francisco (CA)",
                    "Seattle (WA)",
                    "Atlanta (GA)",
                    "New York City (NY)",
                    "Portland (OR)",
                    "Austin (TX)",
                    "Portland (ME)",
                ],
                # multiple = True,
                multiple=False,
                selected = "Boston (MA)"
            )


        @render_plotly
        def sales_over_time():
            df = dat()
            # print(list(df.city.unique()))
            sales = df.groupby(["city", "month"])["quantity_ordered"].sum().reset_index()
            # sales_by_city = sales[sales["city"].isin(input.city())]
            sales_by_city = sales[sales["city"] == input.city()]
            month_orders = calendar.month_name[1:]
            fig = px.bar(
                sales_by_city,
                x="month",
                y="quantity_ordered",
                title = f"Sales over Time -- {input.city()}",
                category_orders = {"month": month_orders},
            )
            return fig


with ui.layout_columns(col_widths = (6, 2, 2)):
    with ui.navset_card_underline(id="tab"):  
        with ui.nav_panel("Top Sellers"):
            @render_plotly
            def plot1():
                df = dat()
                top_sales = df.groupby('product')['quantity_ordered'].sum().nlargest(input.n()).reset_index()
                fig = px.bar(top_sales, x = "product", y = "quantity_ordered")
                return fig
            ui.input_numeric("n", "Number of Items", 5, min=0, max=20)


        with ui.nav_panel("Top Sellers Value ($)"):
            "Panel B content"

        with ui.nav_panel("Lowest Sellers"):
            "Panel C content"

        with ui.nav_panel("Lowest Sellers Value ($)"):
            "Page D content"  
            
    with ui.card():
        "placeholder" 
        

    with ui.card():
        "placeholder"

with ui.card():
    ui.card_header("sample sales data")
    @render.data_frame
    def sample_sales_data():
        return dat().head(100)
