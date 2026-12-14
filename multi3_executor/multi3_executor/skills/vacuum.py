from threading import Event

class VacuumSkill():
    def __init__(self, node) -> None:
        self.node = node
        self.node.get_logger().info(f"Setting up skill: {self.__class__.__name__}")
        self.exec_event = Event()
    
    def exec(self, params, time_scale: float = 1.0):
        time_to_goal = (params["size"] * 3.5 if "size" in params else 20) * time_scale

        self.node.get_logger().info(f"Simulating vacuum skill ({time_to_goal}s to complete)...")

        self.exec_event.wait(time_to_goal)
        self.exec_event.clear()

        self.node.get_logger().info(f"Vacuum completed!")