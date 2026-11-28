def project_identity():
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
    print(f"""
    {"=" * 35} 
            {project_name}
    {"=" * 35} \n
    game_type: {game_type}
    version: {version}
    developer: {developer}
    Planned Systems: {planned_systems}
    World Status: {state}\n
    {"=" * 35}""")
project_identity()