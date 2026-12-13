class GameInterpreter:
    def __init__(self):  # <-- Removed 'game' parameter here
        self.entities_map = {}
        self.events_map = {}
        self.event_logs = []  # Must be a list to store log strings

    def log_event(self, message):
        self.event_logs.append(str(message))

    def execute(self, ast_nodes):
        for node in ast_nodes:
            command_type = node[0]

            if command_type == "SPAWN_ENTITY":
                entity_name = node[1]
                pos_x = node[2]
                pos_y = node[3]
                properties = node[4]  # Dictionary of HP, SPEED, etc.
                
                self.entities_map[entity_name] = {
                    "x": pos_x,
                    "y": pos_y,
                    **properties
                }
                self.log_event(f"Spawned '{entity_name}' at ({pos_x}, {pos_y})")

            elif command_type == "MOVE":
                entity_name = node[1]
                direction = node[2]
                distance = node[3]

                if entity_name in self.entities_map:
                    current_x = self.entities_map[entity_name]["x"]
                    current_y = self.entities_map[entity_name]["y"]

                    if direction == "UP":
                        self.entities_map[entity_name]["y"] = current_y - distance
                    elif direction == "DOWN":
                        self.entities_map[entity_name]["y"] = current_y + distance
                    elif direction == "LEFT":
                        self.entities_map[entity_name]["x"] = current_x - distance
                    elif direction == "RIGHT":
                        self.entities_map[entity_name]["x"] = current_x + distance

                    new_x = self.entities_map[entity_name]["x"]
                    new_y = self.entities_map[entity_name]["y"]
                    self.log_event(f"Moved '{entity_name}' {direction} by {distance}. New Pos: ({new_x}, {new_y})")

            elif command_type == "ON_EVENT":
                event_type = node[1]
                actions = node[2]
                self.events_map[event_type] = actions
                self.log_event(f"Registered trigger handler for event: {event_type}")

        return self.event_logs, self.entities_map


