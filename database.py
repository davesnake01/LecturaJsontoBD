import pyodbc

database = pyodbc.connect('DSN=sqlserverdatasource10;DATABASE=LPI;UID=sa;PWD=')  #Modo Local
database05 = pyodbc.connect('DSN=sqlserverdatasource5;DATABASE=RobotChile;UID=sa;PWD=')  #Modo Local
#databasesimbiu = pyodbc.connect('DSN=sqlserverdatasourceSimbiu;DATABASE=GCFucoda;UID=simbiu_chile_2023;PWD=l4HBk2gJOer8plL')