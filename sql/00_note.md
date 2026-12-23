# create db
sqlite3 name.db < esquema.sql  
sqlite3 name.db < datos.sql  
sqlite3 -header -column name.db "SELECT * FROM tabla1;" --header(name colum) colum(table format)  