from threading import Event

class UndockSkill():
    def __init__(self, node) -> None:
        self.node = node
        self.virtual_state = node.virtual_state
        self.node.get_logger().info(f"Setting up skill: {self.__class__.__name__}")
        self.exec_event = Event()
    
    def exec(self, params, time_scale: float = 1.0):
        self.node.get_logger().info(f"Simulating undock skill...")

        time_to_goal = 4 * time_scale

        self.exec_event.wait(time_to_goal)
        self.exec_event.clear()

        self.virtual_state["docked"] = False

        self.node.get_logger().info(f"Undock completed!")