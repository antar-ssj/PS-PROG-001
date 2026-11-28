project_name =  'PHILOSOPHER\'S STONE'
game_type = "Living World Simulation"
version = 0.1
developer = 'Antar'
planned = 12
is_active = True
if is_active == True:
    state = 'Initializing'
else:
    state = 'non Initializing'

print(f'{"=" * 24}, "\n",{project_name},"\n",{"=" * 24},"\n",game_type: {game_type},"\n" ,version: {version},"\n",developer: {developer},"\n",Planned Systems: {planned},"\n",World Status: {state},"\n", {"=" * 24} ')