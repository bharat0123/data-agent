import psycopg2

class DatabaseUtil:
    def __init__(self, dbConfig: dict):
        self.dbConfig = dbConfig

        try:
            self.connection = psycopg2.connect(**self.dbConfig)
        except Exception as e:
            print(f"Error connecting to database: {e}")
            self.connection = None

    def schema_details(self, schema_name: str):
        try:
            schema_info_context = f"Database schema: {schema_name}\n"
            connection = self.connection
            cursor = connection.cursor()

            # Getting tables list from the schema
            cursor.execute(f"SELECT table_name FROM information_schema.tables WHERE table_schema = %s", (schema_name,))
            tables_list = cursor.fetchall()

            for table in tables_list:
                table_name = table[0]
                table_info_context = f"Table: {table_name}\n"

                # Adding columns details to the table info context
                cursor.execute(f"SELECT column_name, data_type FROM information_schema.columns WHERE table_schema = %s AND table_name = %s", (schema_name, table_name))
                columns_list = cursor.fetchall()
                for column in columns_list:
                    column_name = column[0]
                    column_data_type = column[1]
                    table_info_context += f"Column: {column_name} ({column_data_type})\n"
                schema_info_context += table_info_context

                # Adding sample data
                cursor.execute(f"SELECT * FROM {schema_name}.{table_name} LIMIT 5")
                sample_data = cursor.fetchall()
                schema_info_context += f"Sample data:\n"
                for row in sample_data:
                    schema_info_context += f"{row}\n"
            
        except Exception as e:
            print(f"Error getting schema details: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()
        return schema_info_context

    def execute_sql(self, sql_query: str):
        try:
            cursor = self.connection.cursor()
            cursor.execute(sql_query)
            result = cursor.fetchall()
            return str(result)
        except Exception as e:
            print(f"Error executing SQL query: {e}")
            return None
        finally:
            if cursor:
                cursor.close()