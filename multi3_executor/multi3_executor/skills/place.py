from threading import Event

class PlaceSkill():
    def __init__(self, node) -> None:
        self.node = node
        self.node.get_logger().info(f"Setting up skill: {self.__class__.__name__}")
        self.exec_event = Event()
    
    def exec(self, params, time_scale: float = 1.0):
        self.node.get_logger().info(f"Simulating place skill...")

        item_weight = params["weight"]

        time_to_goal = item_weight * time_scale

        self.exec_event.wait(time_to_goal)
        self.exec_event.clear()

        self.node.get_logger().info(f"Place completed!")