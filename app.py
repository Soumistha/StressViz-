# from flask import Flask, render_template, request, redirect, url_for
# from connect import fetch_data, add_data, run_custom_query
# import plotly.graph_objs as go
# import plotly
# import json


# app = Flask(__name__)

# @app.route("/", methods=["GET", "POST"])
# def index():
    # df = fetch_data()
    # graphJSON = None
    # selected_attr = None

    # if request.method == "POST" and "attribute" in request.form:
        # selected_attr = request.form["attribute"]
        # if selected_attr in df.columns:
            # trace = go.Scatter(
                # x=df[selected_attr],
                # y=df["stress_level"],
                # mode="lines+markers",
                # marker=dict(color='#636efa'),
                # line=dict(color='#636efa')
            # )
            # layout = go.Layout(
                # title=f'Stress Levels vs {selected_attr.replace("_"," ").title()}',
                # xaxis=dict(title=selected_attr.replace("_"," ").title()),
                # yaxis=dict(title='Stress Level'),
                # font=dict(family="Times New Roman")
            # )
            # fig = go.Figure(data=[trace], layout=layout)
            # graphJSON = json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)

    # return render_template("index.html", df=df, graphJSON=graphJSON, selected_attr=selected_attr)


# @app.route("/add-data", methods=["POST"])
# def add_data_route():
    # df = fetch_data()
    # data_dict = {}
    # for col in df.columns:
        # if col in request.form:
            # value = request.form.get(col)
            # if value.isdigit():
                # data_dict[col] = int(value)
            # else:
                # data_dict[col] = value
    # add_data(data_dict)
    # return redirect(url_for('index'))


# @app.route("/custom-query", methods=["POST"])
# def custom_query():
    # query = request.form.get("query")
    # df_result = None
    # error = None
    # if query:
        # try:
            # df_result = run_custom_query(query)
        # except Exception as e:
            # error = str(e)
    # return render_template("custom_query.html", df_result=df_result, error=error, query=query)

# if __name__ == "__main__":
    # app.run(debug=True)


from flask import Flask, render_template, request, redirect, url_for # for building the website
from connect import get_connection, fetch_columns, fetch_data # get functions from connect.py
import pandas as pd # for data analysis
import plotly.express as px
import plotly #graphs
import json

app = Flask(__name__)
#flash app

@app.route("/", methods=["GET", "POST"])
#main page  

def index():
    #database
    df = fetch_data()
    columns = fetch_columns()
    selected_attr = request.form.get("attribute")
    graphHTML = None

    # Generate Stress Levels vs Attribute graph
    if selected_attr:
        avg_df = df.groupby(selected_attr, as_index=False)["stress_level"].mean()
        fig = px.scatter(
            avg_df,
            x=selected_attr,
            y="stress_level",
            title=f"Stress Levels vs {selected_attr}",
            color=selected_attr,           # colors based on attribute values
            size="stress_level",           
            template="plotly_white"
        )
        fig.update_traces(mode='lines+markers')

        graphHTML = fig.to_html(full_html=False)

    # Handle Custom Query
    query = request.form.get("query")
    query_result = None
    query_columns = None
    query_error = None
    if query:
        conn = get_connection()
        cur = conn.cursor()
        try:
            cur.execute(query)

            if query.strip().lower().startswith("select"):
                query_result = cur.fetchall()
                query_columns = [desc[0] for desc in cur.description]
            else:

                conn.commit()
                query_result = [("Query executed successfully",)]
                query_columns = ["Message"]
        except Exception as e:
            query_error = str(e)
        cur.close()
        conn.close()

    # Stress Level Categories
    df_cat = df.copy()
    df_cat["stress_category"] = pd.cut(df_cat["stress_level"], bins=[-1,0,1,2], labels=["Low","Medium","High"])
    category_counts = df_cat["stress_category"].value_counts().to_dict()

    # Success message after adding data
    message = request.args.get("message")

    return render_template(
        "index.html",
        columns=columns,
        graphHTML=graphHTML,
        query_result=query_result,
        query_columns=query_columns,
        query_error=query_error,
        category_counts=category_counts,
        table_name="stress_data",
        message=message,
        selected_attr=selected_attr
    )

# to insert new data
@app.route("/add_data", methods=["POST"])
def add_data():
    data = request.form.to_dict()
    conn = get_connection()
    cur = conn.cursor()
    try:
        placeholders = ', '.join(['%s'] * len(data))
        columns = ', '.join(data.keys())
        values = list(data.values())
        query = f"INSERT INTO stress_data ({columns}) VALUES ({placeholders})"
        cur.execute(query, values)
        conn.commit()
    except Exception as e:
        cur.close()
        conn.close()
        return redirect(url_for('index', message=f"Error: {str(e)}"))
    finally:
        cur.close()
        conn.close()
    return redirect(url_for('index', message="Data added successfully!"))


#runs the flask app on all ips ,port 5000
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
