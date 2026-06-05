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
 if task ["id"] == task_id: 
  task [" done "] = True 
return True
return False



def delete_task ( task_id : int) -> bool :
  """ Supprime une tache par son ID. Retourne True si
supprimee ."""
global tasks
initial_length = len( tasks )
tasks = [t for t in tasks if t["id"] != task_id ]
return len( tasks ) < initial_length