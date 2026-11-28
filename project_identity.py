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
print("=" * 35 + "\n")
print(f'      {project_name}\n')
print("=" * 35 + "\n")
print()
print(f'game_type: {game_type} \nversion: {version} \ndeveloper: {developer} \nPlanned Systems: {planned_systems} \nWorld Status: {state} \n')
print("=" * 35)