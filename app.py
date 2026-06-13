from flask import Flask, render_template, request
from utils import preprocess_and_save
import pandas as pd
from groq import Groq
import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    df_html = ""
    df_preview_html = ""
    result_html = ""
    code_generated = ""
    result_image = ""

    if request.method == "POST":
        file = request.files.get("file")
        query = request.form.get("query")
        groq_key = request.form.get("api_key")

        if not groq_key:
            message = "Please enter your Groq API key."

        elif file:
            # Preprocess dataset
            df, cols, df_html, df_sample, err = preprocess_and_save(file)

            if err:
                message = err

            else:
                df_preview_html = df.head().to_html(classes="table-auto w-full")

                if query:
                    try:
                        # ---------- PROMPT AMÉLIORÉ ----------
                        prompt = f"""
You are a Python data analyst.
Your job is to generate ONLY Python code (no explanations).

Information about the pandas DataFrame 'df':

Columns:
{cols}

First 5 rows sample:
{df_sample}

User question:
{query}

Rules:
- Use only pandas and matplotlib (if needed)
- Do NOT import anything except matplotlib.pyplot
- The DataFrame is named df
- The final output must be in a variable named result
- Never print anything
- If you generate a plot, use plt
"""

                        # ---------- GROQ ----------
                        client = Groq(api_key=groq_key)
                        chat_completion = client.chat.completions.create(
                            messages=[{"role": "user", "content": prompt}],
                            model="llama-3.3-70b-versatile"
                        )

                        code_generated = chat_completion.choices[0].message.content
                        code_generated = code_generated.strip("```python").strip("```")

                        # ---------- EXECUTION DU CODE ----------
                        local_vars = {"df": df, "plt": plt}
                        plt.close("all")  # reset figures before code execution

                        exec(code_generated, {}, local_vars)

                        # ---------- RÉCUPÉRATION DU RESULT ----------
                        result = local_vars.get("result", "No result generated.")

                        if isinstance(result, pd.DataFrame):
                            result_html = result.to_html(classes="table-auto w-full")
                        else:
                            result_html = str(result)

                        # ---------- EXTRACTION DU GRAPH ----------
                        if plt.get_fignums():
                            buffer = io.BytesIO()
                            plt.savefig(buffer, format="png", bbox_inches="tight")
                            buffer.seek(0)

                            result_image = base64.b64encode(buffer.read()).decode("utf-8")

                            plt.close()

                    except Exception as e:
                        message = f"Error running Groq-generated code: {e}"

        else:
            message = "Please upload a file."

    return render_template(
        "index.html",
        message=message,
        df_html=df_html,
        df_preview_html=df_preview_html,
        code_generated=code_generated,
        result_html=result_html,
        result_image=result_image,
    )


if __name__ == "__main__":
    app.run(debug=True)
