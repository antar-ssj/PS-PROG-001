project_name =  'PHILOSOPHER\'S STONE'
game_type = "Living World Simulation"
version = 0.1
developer = 'Antar'
planned_systems = 12
is_active = True
if is_active:
    state = 'Initializing'
else:
    state = 'non Initializing'
print(f"""{"=" * 35} \n
      {project_name}\n
{"=" * 35}  \n
game_type: {game_type} \n
version: {version} \n
developer: {developer} \n
Planned Systems: {planned_systems} \n
World Status: {state} \n
{"=" * 35}""")