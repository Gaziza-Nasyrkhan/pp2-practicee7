import psycopg2
from config import load_config

def update_vendor(vendor_id, vendor_name):
    sql = """
    UPDATE vendors
    SET vendor_name = %s
    WHERE vendor_id = %s
    """

    try:
        config = load_config()

        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (vendor_name, vendor_id))
                print(cur.rowcount)

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)

if __name__ == '__main__':
    update_vendor(1, "3M Corp")