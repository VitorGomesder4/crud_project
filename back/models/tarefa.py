class Tarefa():

    #nome_tarefa = activity name, desc = description

    def __init__(self, task_id: int, nome_tarefa: str, desc_tarefa: str) -> None:
        self.__task_id = task_id #Tasks ids dont have setters
        self.__nome_tarefa = nome_tarefa.strip()
        self.__desc_tarefa = desc_tarefa.strip()
        self.__complete = False #complete: bool if the task is completed, starts as false


    @property
    def get_id(self):
        return self.__task_id

    #============================================
    #activity name getter and setter

    @property
    def nome_tarefa(self):
        return self.__nome_tarefa

    @nome_tarefa.setter
    def nome_tarefa(self, novo_nome: str):
        self.__nome_tarefa = novo_nome.strip()
    #============================================


    #============================================
    #description getter and setter

    @property
    def desc_tarefa(self):
        return self.__nome_tarefa

    @desc_tarefa.setter
    def desc_tarefa(self, nova_desc: str):
        self.__desc_tarefa = nova_desc.strip()
    #============================================