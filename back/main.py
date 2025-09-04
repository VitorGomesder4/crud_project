from flask import Flask, request, jsonify
from models.tarefa import Tarefa
import mysql.connector

app = Flask(__name__)

#db = mysql.connector.connect(
#    host="localhost",
#    user="seu_usuario",
#    password="sua_senha",
#    database="nome_do_banco"
#)

db = mysql.connector.connect( #creating a connection with our database
    host="localhost",
    user="flaskuser",
    password="4969",
    database="tarefas_db"
)


taskidcontrol = 1 #task.id variable, starts at 1

@app.route("/tasks", methods=['POST'])
def create_task():

    global taskidcontrol

    data = request.get_json() #getting a request of json for our object

    #Creating task object
    new_task = Tarefa(
        task_id = taskidcontrol, 
        nome_tarefa = data['nome_tarefa'], 
        desc_tarefa = data['desc_tarefa']
        )
    
    #creating a cursor object to execute sql commands
    cursor = db.cursor()
    
    #our query command that sends our object values to table values:
    sql = "INSERT INTO TAREFAS (task_id, nome_tarefa, desc_tarefa) VALUES (%s, %s, %s)"
    
    #wich values the cursor is gonna point to for the query command
    values = (new_task.get_id(), new_task.nome_tarefa, new_task.desc)

    #executing sql query with values
    cursor.execute(sql, values)

    #commiting the changes to the runnig database
    db.commit()


    return jsonify({"message": "New task created", "id": new_task.get_id()})

if __name__ == "__main__":
    app.run(debug=True)