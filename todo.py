""" Gestionnaire de taches en ligne de commande .""" 
tasks = [] 
def add_task ( title : str) -> dict : 
 """ Ajoute une tache et retourne le dictionnaire cree ."""
 task = {"id": len( tasks ) + 1, " title ": title , " done ": False } 
 tasks . append ( task ) 
 return task 
def complete_task ( task_id : int) -> bool : 
 """ Marque une tache comme terminee . Retourne True si trouvee . """ 
for task in tasks : 
 if task ["id"] == task_id : 
  task [" done "] = True 
   