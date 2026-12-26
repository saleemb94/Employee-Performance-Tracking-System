"""Database access for the tenders database.

Insert and delete functions return None / a row count on success and the
exception on failure, so the GUI can show it. Query functions return a flat
list of values and let database errors propagate.
"""
import psycopg2

from config import config

# Only these names may be placed in SQL text; all values are passed as parameters.
COLUMNS = {
    "items": ("item_id", "item_name", "item_price"),
    "employees": ("emp_id", "first_name", "last_name", "target"),
    "customers": ("customer_id", "customer_name", "customer_loc"),
    "tenders": ("tender_id", "tender_title", "announced_in", "submitted_in", "customer_id", "emp_id"),
    "won": ("tender_id",),
    "lost": ("tender_id", "winning_company"),
    "offered_in": ("item_id", "tender_id"),
    "managed_by": ("customer_id", "emp_id"),
    "installations": ("serial_num", "model", "delivery_date", "installation_date",
                      "warranty_duration", "installation_loc", "customer_id", "tender_id"),
}


def _check(table, *columns):
    if table not in COLUMNS:
        raise ValueError(f"Unknown table: {table!r}")
    for column in columns:
        if column not in COLUMNS[table]:
            raise ValueError(f"Unknown column for {table}: {column!r}")


def connect():
    """Check that the database can be reached."""
    connection = None
    try:
        print("connecting to the postgreSQL database ...")
        connection = psycopg2.connect(**config())
        cur = connection.cursor()
        cur.execute("SELECT version()")
        print("postgreSQL database Version: ", cur.fetchone())
        cur.close()
    except Exception as error:
        print(error)
    finally:
        if connection is not None:
            connection.close()
            print("Database connection is terminated.")


def _run(statements):
    """Run (sql, params) pairs in ONE transaction; return the last row count."""
    conn = psycopg2.connect(**config())
    try:
        cur = conn.cursor()
        count = 0
        for sql, params in statements:
            cur.execute(sql, params)
            count = cur.rowcount
        conn.commit()
        cur.close()
        return count
    finally:
        conn.close()  # an uncommitted transaction is rolled back


def _query(sql, params=()):
    conn = psycopg2.connect(**config())
    try:
        cur = conn.cursor()
        cur.execute(sql, params)
        rows = cur.fetchall()
        cur.close()
        return rows
    finally:
        conn.close()


def _flat(sql, params=()):
    return [value for row in _query(sql, params) for value in row]


def _insert_statement(table, data):
    # Blank fields are left out so that the column default (or NOT NULL) applies
    data = [(column, value) for column, value in data if value is not None and value != ""]
    if not data:
        raise ValueError("Please fill in the required fields.")
    columns = [column for column, _ in data]
    _check(table, *columns)
    names = ", ".join(columns)
    marks = ", ".join(["%s"] * len(data))
    return f"INSERT INTO {table} ({names}) VALUES ({marks})", tuple(value for _, value in data)


def insert_many(rows):
    """Insert (table, data) pairs together: either all are saved or none."""
    try:
        _run([_insert_statement(table, data) for table, data in rows])
    except Exception as error:
        print(error)
        return error
    return None


def insert_Customer(data):
    return insert_many([("customers", data)])


def insert_Item(data):
    return insert_many([("items", data)])


def insert_Tender(data):
    return insert_many([("tenders", data)])


def insert_Employee(data):
    return insert_many([("employees", data)])


def insert_Installation(data):
    return insert_many([("installations", data)])


def insert_Won(data):
    return insert_many([("won", data)])


def insert_OfferedIn(data):
    return insert_many([("offered_in", data)])


def insert_ManagedBy(data):
    return insert_many([("managed_by", data)])


def insert_Lost(data):
    return insert_many([("lost", data)])


def update(Tname, data, rdata):
    """Set data = (column, value) where rdata = (column, value)."""
    try:
        _check(Tname, data[0], rdata[0])
        return _run([(f"UPDATE {Tname} SET {data[0]} = %s WHERE {rdata[0]} = %s", (data[1], rdata[1]))])
    except Exception as error:
        print(error)
        return error


def delete(Tname, data):
    """Delete the rows where data = (column, value); return how many."""
    try:
        _check(Tname, data[0])
        if data[1] is None or str(data[1]).strip() == "":
            raise ValueError("Please enter a value to delete by.")
        # Passed as text: PostgreSQL converts it to the type of the column
        return _run([(f"DELETE FROM {Tname} WHERE {data[0]} = %s", (str(data[1]).strip(),))])
    except Exception as error:
        print(error)
        return error


def find_id(table, id_column, name_column, name):
    """Return the id of the single row with this name."""
    _check(table, id_column, name_column)
    label = table[:-1]
    if not name:
        raise ValueError(f"Please choose a {label}.")
    ids = _flat(f"SELECT {id_column} FROM {table} WHERE {name_column} = %s", (name,))
    if not ids:
        raise ValueError(f"No {label} named {name!r}.")
    if len(ids) > 1:
        raise ValueError(f"More than one {label} is named {name!r}: {', '.join(map(str, ids))}.")
    return ids[0]


def get_allEmployees():
    return _flat("SELECT emp_id, first_name, last_name, target FROM employees ORDER BY emp_id")


def get_allTenders(Q):
    """Q is 'all', 'won' or 'lost'."""
    extra = {"all": "", "won": ", I.item_price AS tender_value", "lost": ", L.winning_company"}
    joins = {"all": "", "won": "JOIN won W ON W.tender_id = T.tender_id",
             "lost": "JOIN lost L ON L.tender_id = T.tender_id"}
    if Q not in extra:
        raise ValueError(f"Unknown tender list: {Q!r}")
    return _flat(f"""SELECT T.tender_id, T.tender_title, I.item_name AS offered_item, T.announced_in,
                            T.submitted_in, C.customer_name, EMP.first_name AS worked_by{extra[Q]}
                     FROM tenders T
                     {joins[Q]}
                     LEFT JOIN employees EMP ON EMP.emp_id = T.emp_id
                     LEFT JOIN customers C ON C.customer_id = T.customer_id
                     LEFT JOIN offered_in OI ON OI.tender_id = T.tender_id
                     LEFT JOIN items I ON I.item_id = OI.item_id
                     ORDER BY T.tender_id""")


def get_allItems():
    return _flat("SELECT item_id, item_name, item_price FROM items ORDER BY item_id")


def get_allInstallations():
    return _flat("""SELECT I.serial_num, I.model, I.delivery_date, I.installation_date, I.warranty_duration,
                           I.installation_loc, C.customer_name, I.tender_id
                    FROM installations I
                    LEFT JOIN customers C ON C.customer_id = I.customer_id
                    ORDER BY I.serial_num""")


def get_allCustomers():
    return _flat("""SELECT C.customer_id, C.customer_name, C.customer_loc, E.first_name AS managing_employee
                    FROM customers C
                    LEFT JOIN managed_by MB ON MB.customer_id = C.customer_id
                    LEFT JOIN employees E ON E.emp_id = MB.emp_id
                    ORDER BY C.customer_id""")


def get_employeeNames():
    return _flat("SELECT first_name FROM employees ORDER BY first_name")


def get_tendersNames():
    """Titles of won tenders (installations belong to won tenders only)."""
    return _flat("""SELECT T.tender_title FROM tenders T
                    JOIN won W ON T.tender_id = W.tender_id ORDER BY T.tender_title""")


def get_ItemsNames():
    return _flat("SELECT item_name FROM items ORDER BY item_name")


def get_CustomersNames():
    return _flat("SELECT customer_name FROM customers ORDER BY customer_name")


def EmployeesYearlyPerformance():
    # Only won tenders count towards the target. Items are summed per tender
    # first, so a tender with several items is still counted once.
    return _flat("""SELECT EMP.emp_id, EMP.first_name, DATE_PART('year', T.submitted_in) AS year, EMP.target,
                           COALESCE(SUM(CASE WHEN W.tender_id IS NOT NULL THEN V.value ELSE 0 END), 0) AS achieved_target,
                           COUNT(DISTINCT W.tender_id) AS won_tenders,
                           COUNT(DISTINCT CASE WHEN L.tender_id IS NOT NULL THEN T.tender_id END) AS lost_tenders
                    FROM employees EMP
                    LEFT JOIN tenders T ON T.emp_id = EMP.emp_id
                    LEFT JOIN won W ON W.tender_id = T.tender_id
                    LEFT JOIN (SELECT DISTINCT tender_id FROM lost) L ON L.tender_id = T.tender_id
                    LEFT JOIN (SELECT OI.tender_id, SUM(IT.item_price) AS value
                               FROM offered_in OI JOIN items IT ON IT.item_id = OI.item_id
                               GROUP BY OI.tender_id) V ON V.tender_id = T.tender_id
                    GROUP BY EMP.emp_id, EMP.first_name, EMP.target, DATE_PART('year', T.submitted_in)
                    ORDER BY EMP.emp_id, year""")


def TendersYearlyReport():
    return _flat("""SELECT DATE_PART('year', T.submitted_in) AS year,
                           COUNT(DISTINCT W.tender_id) AS won_tenders, COUNT(DISTINCT L.tender_id) AS lost_tenders
                    FROM tenders T
                    LEFT JOIN won W ON W.tender_id = T.tender_id
                    LEFT JOIN lost L ON L.tender_id = T.tender_id
                    GROUP BY DATE_PART('year', T.submitted_in)
                    ORDER BY year""")


def InstallationsReport():
    return _flat("""SELECT DATE_PART('year', installation_date) AS year, COUNT(serial_num) AS installations_count
                    FROM installations
                    GROUP BY DATE_PART('year', installation_date)
                    ORDER BY year""")


if __name__ == '__main__':
    connect()
