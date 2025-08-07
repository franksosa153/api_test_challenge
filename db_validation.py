# si tuviera acceso a la base haria algo asi

# from pyodbc import connect

# def validar_en_base(person_id):
#     conn = connect('DRIVER={ODBC Driver 17 for SQL Server};SERVER=localhost;DATABASE=Test;UID=user;PWD=pass')
#     cursor = conn.cursor()
#     cursor.execute("SELECT * FROM Worldsys WHERE personId = ?", person_id)
#     result = cursor.fetchall()
#     conn.close()
#     return len(result) > 0

# assert validar_en_base(111)
