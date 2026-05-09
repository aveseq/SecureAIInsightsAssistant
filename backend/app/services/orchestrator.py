from app.tools.sql_tool import run_query

from app.tools.pdf_tool import search_pdf

from app.services.llm_service import ask_llm

def process_query(user_query):

    sql_data = run_query("""

    SELECT title, rating
    FROM movies
    ORDER BY rating DESC
    LIMIT 5

    """)

    pdf_data = search_pdf(user_query)

    prompt = f"""

    User Question:
    {user_query}

    SQL Data:
    {sql_data}

    PDF Data:
    {pdf_data}

    You are an entertainment business analyst.

    Give detailed insights.

    Mention:
    - top findings
    - business reasoning
    - recommendations
    - sources used

    """

    return ask_llm(prompt)