
import streamlit as st
import sqlite3
import os

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Library Book Tracker",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# 2. DATABASE CONFIGURATION
# ==================================================

os.makedirs("data", exist_ok=True)

DB_PATH = "data/library.db"


def get_db():
    return sqlite3.connect(DB_PATH)


def create_table():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            status TEXT DEFAULT 'Available'
        )
    """)

    conn.commit()
    conn.close()


def get_all_books():
    conn = get_db()

    books = conn.execute(
        "SELECT * FROM books ORDER BY id DESC"
    ).fetchall()

    conn.close()
    return books


create_table()

# ==================================================
# 3. PROFESSIONAL UI DESIGN
# ==================================================

st.markdown("""
<style>

/* MAIN PAGE */

.stApp {
    background-color: #F4F7FB;
    color: #243247;
    font-family: Arial, sans-serif;
}

.block-container {
    max-width: 1250px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* MAIN HEADING */

.main-heading {
    color: #17365D !important;
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 8px;
}

.sub-heading {
    color: #64748B !important;
    font-size: 17px;
    margin-bottom: 20px;
}

/* GENERAL TEXT */

.stApp p,
.stApp label {
    color: #334155;
}

/* SECTION HEADINGS */

h2, h3 {
    color: #17365D !important;
    font-weight: 750 !important;
}

/* SIDEBAR BACKGROUND */

section[data-testid="stSidebar"] {
    background-color: #142D4E !important;
    min-width: 280px;
}

/* SIDEBAR TEXT */

section[data-testid="stSidebar"] p {
    color: #FFFFFF !important;
    font-size: 17px !important;
}

/* SIDEBAR TITLE */

section[data-testid="stSidebar"] h2 {
    color: #FFFFFF !important;
    font-size: 30px !important;
    font-weight: 800 !important;
}

/* SIDEBAR RADIO LABEL */

section[data-testid="stSidebar"] div[data-testid="stRadio"] > label {
    color: #FFFFFF !important;
    font-size: 18px !important;
    font-weight: 700 !important;
}

/* SIDEBAR NAVIGATION BUTTONS */

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background-color: #25466D !important;
    border: 1px solid #42658A !important;
    border-radius: 12px !important;
    padding: 13px 15px !important;
    margin-bottom: 12px !important;
    min-height: 48px !important;
    transition: 0.2s ease-in-out;
}

/* SIDEBAR BUTTON FONT */

section[data-testid="stSidebar"] div[role="radiogroup"] label p {
    color: #FFFFFF !important;
    font-size: 18px !important;
    font-weight: 700 !important;
}

/* SELECTED SIDEBAR BUTTON */

section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
    background-color: #06B6D4 !important;
    border: 2px solid #67E8F9 !important;
}

/* SELECTED BUTTON TEXT */

section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p {
    color: #082F49 !important;
    font-weight: 800 !important;
}

/* SIDEBAR HOVER */

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background-color: #3875A8 !important;
    border-color: #7DD3FC !important;
}

/* SIDEBAR DIVIDER */

section[data-testid="stSidebar"] hr {
    border-color: #52708F !important;
    margin-top: 25px !important;
    margin-bottom: 25px !important;
}

/* DASHBOARD METRIC CARDS */

div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 22px;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.05);
}

div[data-testid="stMetricLabel"] p {
    color: #64748B !important;
    font-size: 15px !important;
    font-weight: 600 !important;
}

div[data-testid="stMetricValue"] {
    color: #17365D !important;
    font-size: 32px !important;
    font-weight: 800 !important;
}

/* INPUT BOXES */

.stTextInput input {
    background-color: #FFFFFF !important;
    color: #243247 !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 9px !important;
    min-height: 45px;
    font-size: 16px !important;
}

/* INPUT LABELS */

.stTextInput label,
.stSelectbox label {
    color: #334155 !important;
    font-size: 16px !important;
    font-weight: 650 !important;
}

/* DROPDOWN */

.stSelectbox div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #243247 !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 9px !important;
}

/* BUTTON DESIGN */

.stButton button,
.stFormSubmitButton button {
    background-color: #2563EB !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 9px !important;
    min-height: 43px;
    font-size: 15px !important;
    font-weight: 700 !important;
    transition: 0.2s;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background-color: #17365D !important;
    color: #FFFFFF !important;
    border: none !important;
}

/* BOOK CARDS */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE4EF;
    border-radius: 14px;
    padding: 12px;
    margin-bottom: 12px;
}

/* STATUS MESSAGES */

div[data-testid="stAlert"] {
    border-radius: 10px;
}

/* DIVIDER */

hr {
    border-color: #DCE4EF !important;
}

/* FOOTER */

.footer {
    color: #64748B !important;
    text-align: center;
    padding: 20px;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# 4. SIDEBAR NAVIGATION
# ==================================================

st.sidebar.markdown("""
<h2 style="
    color:white;
    font-size:30px;
    font-weight:800;
">
    📚 BookTrack
</h2>

<p style="
    color:#DCEAFE;
    font-size:16px;
">
    Library Management System
</p>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.markdown("""
<p style="
    color:#93C5FD;
    font-size:15px;
    font-weight:800;
">
    MAIN MENU
</p>
""", unsafe_allow_html=True)

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Add New Book",
        "Book Collection"
    ],
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.markdown("""
<p style="
    color:#CBD5E1;
    font-size:15px;
    line-height:1.8;
">
    Manage your library efficiently.
    <br><br>
    📖 Organize books
    <br>
    🔍 Search records
    <br>
    📚 Track availability
</p>
""", unsafe_allow_html=True)

# ==================================================
# 5. MAIN PAGE HEADER
# ==================================================

st.markdown("""
<div class="main-heading">
    📚 Library Book Tracker
</div>

<div class="sub-heading">
    Organize books, manage borrowing and track library availability.
</div>
""", unsafe_allow_html=True)

st.divider()

# ==================================================
# 6. DASHBOARD
# ==================================================

all_books = get_all_books()

if menu == "Dashboard":

    st.subheader("📊 Library Overview")

    total = len(all_books)

    available = sum(
        1 for book in all_books
        if book[3] == "Available"
    )

    issued = sum(
        1 for book in all_books
        if book[3] == "Issued"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("📚 Total Books", total)

    col2.metric("✅ Available Books", available)

    col3.metric("📖 Issued Books", issued)

    st.divider()

    st.subheader("📘 Recently Added Books")

    if all_books:

        for book in all_books[:5]:

            with st.container(border=True):

                c1, c2, c3 = st.columns([3, 2, 1])

                c1.markdown(f"### 📘 {book[1]}")
                c1.caption(f"Author: {book[2]}")

                if book[3] == "Available":
                    c2.success("Available")
                else:
                    c2.warning("Issued")

                c3.caption(f"Book ID: {book[0]}")

    else:

        st.info(
            "No books have been added yet. "
            "Go to Add New Book to get started."
        )

# ==================================================
# 7. ADD NEW BOOK
# ==================================================

elif menu == "Add New Book":

    st.subheader("➕ Add New Book")

    st.write(
        "Enter the book information below "
        "to add it to your library."
    )

    with st.container(border=True):

        with st.form("add_book_form"):

            title = st.text_input(
                "Book Title",
                placeholder="Enter book title"
            )

            author = st.text_input(
                "Author Name",
                placeholder="Enter author name"
            )

            submitted = st.form_submit_button(
                "➕ Add Book",
                use_container_width=True
            )

            if submitted:

                if title.strip() and author.strip():

                    conn = get_db()

                    conn.execute(
                        """
                        INSERT INTO books (title, author)
                        VALUES (?, ?)
                        """,
                        (title.strip(), author.strip())
                    )

                    conn.commit()
                    conn.close()

                    st.success("Book added successfully!")

                    st.rerun()

                else:

                    st.warning(
                        "Please enter both book title and author name."
                    )

# ==================================================
# 8. BOOK COLLECTION AND SEARCH
# ==================================================

elif menu == "Book Collection":

    st.subheader("📖 Book Collection")

    st.write(
        "Search books by title or author "
        "and manage their availability."
    )

    col1, col2 = st.columns([2, 1])

    with col1:

        search = st.text_input(
            "🔍 Search Books",
            placeholder="Enter book title or author name..."
        )

    with col2:

        status_filter = st.selectbox(
            "Filter by Status",
            ["All", "Available", "Issued"]
        )

    # DATABASE SEARCH

    conn = get_db()

    query = """
        SELECT * FROM books
        WHERE (
            LOWER(title) LIKE LOWER(?)
            OR LOWER(author) LIKE LOWER(?)
        )
    """

    search_value = "%" + search.strip() + "%"

    params = [search_value, search_value]

    if status_filter != "All":

        query += " AND status = ?"

        params.append(status_filter)

    query += " ORDER BY id DESC"

    books = conn.execute(
        query,
        params
    ).fetchall()

    conn.close()

    st.markdown(
        f"**Showing {len(books)} book(s)**"
    )

    st.divider()

    # DISPLAY BOOKS

    if books:

        for book in books:

            book_id = book[0]
            title = book[1]
            author = book[2]
            status = book[3]

            with st.container(border=True):

                col1, col2, col3 = st.columns([3, 1.5, 1.5])

                with col1:

                    st.markdown(f"### 📘 {title}")

                    st.caption(f"Author: {author}")

                    st.caption(f"Book ID: {book_id}")

                with col2:

                    if status == "Available":

                        st.success("✅ Available")

                    else:

                        st.warning("📖 Issued")

                with col3:

                    if status == "Available":

                        if st.button(
                            "Issue Book",
                            key=f"issue_{book_id}",
                            use_container_width=True
                        ):

                            conn = get_db()

                            conn.execute(
                                """
                                UPDATE books
                                SET status = 'Issued'
                                WHERE id = ?
                                AND status = 'Available'
                                """,
                                (book_id,)
                            )

                            conn.commit()
                            conn.close()

                            st.success("Book issued successfully!")

                            st.rerun()

                    else:

                        if st.button(
                            "Return Book",
                            key=f"return_{book_id}",
                            use_container_width=True
                        ):

                            conn = get_db()

                            conn.execute(
                                """
                                UPDATE books
                                SET status = 'Available'
                                WHERE id = ?
                                AND status = 'Issued'
                                """,
                                (book_id,)
                            )

                            conn.commit()
                            conn.close()

                            st.success("Book returned successfully!")

                            st.rerun()

    else:

        st.info(
            "No matching books found. "
            "Try another search or add a new book."
        )

# ==================================================
# 9. FOOTER
# ==================================================

st.divider()

st.markdown("""
<div class="footer">
    📚 Library Book Tracker
    <br>
    Developed using Python, Streamlit and SQLite
</div>
""", unsafe_allow_html=True)
